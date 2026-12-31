/* Reel Dinner film games: one set of rooms for every game made from a table kit card.
   Nothing here is reachable except through the functions. A pick stays hidden from the other phones until the
   whole table is in, and the database checks that itself. Rooms go after 12 hours. */
create table if not exists public.table_rooms(
  code text primary key check (code ~ '^[BCDFGHJKMNPQRSTVWXZ]{3}[2-9]$'),
  game text not null check (game ~ '^[a-z0-9-]{2,40}$'),
  state jsonb not null default '{}'::jsonb,
  open smallint not null default 0,
  v integer not null default 0,
  created_at timestamptz not null default now());
create index if not exists table_rooms_created on public.table_rooms(created_at);
create table if not exists public.table_seats(
  code text not null references public.table_rooms(code) on delete cascade,
  seat smallint not null check (seat between 1 and 12),
  key text not null check (length(key) between 20 and 64),
  name text not null check (length(name) between 1 and 22),
  member boolean not null default false,
  out boolean not null default false,
  seen_at timestamptz not null default now(),
  primary key (code, seat), unique (code, key));
create table if not exists public.table_moves(
  code text not null references public.table_rooms(code) on delete cascade,
  round smallint not null check (round between 1 and 60),
  seat smallint not null,
  data jsonb not null,
  primary key (code, round, seat));
alter table public.table_rooms enable row level security;
alter table public.table_seats enable row level security;
alter table public.table_moves enable row level security;
revoke all on public.table_rooms, public.table_seats, public.table_moves from anon, authenticated;

/* which seat a phone holds. Not callable from outside */
create or replace function public.table_who(p_code text, p_key text) returns smallint
language sql stable security definer set search_path to '' as $$
  select s.seat from public.table_seats s join public.table_rooms r on r.code = s.code
   where s.code = upper(p_code) and s.key = p_key and r.created_at > now() - interval '12 hours' $$;

create or replace function public.table_join(p_code text, p_key text, p_name text, p_member boolean default false) returns jsonb
language plpgsql security definer set search_path to '' as $$
declare r public.table_rooms; n smallint; nm text := left(trim(regexp_replace(coalesce(p_name,''), '\s+', ' ', 'g')), 18); base text; k int := 1;
begin
  if length(coalesce(p_key,'')) not between 20 and 64 then raise exception 'bad key'; end if;
  select * into r from public.table_rooms where code = upper(p_code) and created_at > now() - interval '12 hours' for update;
  if not found then return null; end if;
  select seat into n from public.table_seats where code = r.code and key = p_key;
  if found then
    update public.table_seats set out = false, seen_at = now() where code = r.code and seat = n;
    return jsonb_build_object('code', r.code, 'game', r.game, 'seat', n);
  end if;
  select coalesce(max(seat), 0) + 1 into n from public.table_seats where code = r.code;
  if n > 12 then return jsonb_build_object('full', true); end if;
  if nm = '' then nm := 'Guest ' || n; end if;
  base := nm;
  while exists (select 1 from public.table_seats where code = r.code and lower(name) = lower(nm)) loop k := k + 1; nm := base || ' ' || k; end loop;
  insert into public.table_seats(code, seat, key, name, member) values (r.code, n, p_key, nm, coalesce(p_member, false));
  return jsonb_build_object('code', r.code, 'game', r.game, 'seat', n);
end $$;

/* p_show: a game with nothing to hide (bingo), so every move can be seen as it lands */
create or replace function public.table_create(p_game text, p_key text, p_name text, p_member boolean default false, p_show boolean default false) returns jsonb
language plpgsql security definer set search_path to '' as $$
declare c text; abc text := 'BCDFGHJKMNPQRSTVWXZ'; i int; tries int := 0;
begin
  delete from public.table_rooms where created_at < now() - interval '12 hours';
  loop
    c := '';
    for i in 1..3 loop c := c || substr(abc, 1 + floor(random() * length(abc))::int, 1); end loop;
    c := c || (2 + floor(random() * 8)::int)::text;
    begin
      insert into public.table_rooms(code, game, open) values (c, p_game, case when p_show then 99 else 0 end);
      exit;
    exception when unique_violation then tries := tries + 1; if tries > 20 then raise exception 'no code'; end if;
    end;
  end loop;
  return public.table_join(c, p_key, p_name, p_member);
end $$;

create or replace function public.table_look(p_code text) returns text
language sql stable security definer set search_path to '' as $$
  select game from public.table_rooms where code = upper(p_code) and created_at > now() - interval '12 hours' $$;

create or replace function public.table_state(p_code text, p_key text) returns jsonb
language plpgsql security definer set search_path to '' as $$
declare me smallint := public.table_who(p_code, p_key); c text := upper(p_code);
begin
  if me is null then return null; end if;
  update public.table_seats set seen_at = now(), out = false where code = c and seat = me and (out or seen_at < now() - interval '4 seconds');
  return (select jsonb_build_object('v', r.v, 'open', r.open, 'state', r.state, 'seat', me, 'now', floor(extract(epoch from clock_timestamp()) * 1000),
    'seats', (select jsonb_agg(jsonb_build_object('s', s.seat, 'n', s.name, 'm', s.member, 'x', s.out, 'on', s.seen_at > now() - interval '20 seconds') order by s.seat) from public.table_seats s where s.code = c),
    'moves', coalesce((select jsonb_agg(jsonb_build_object('r', m.round, 's', m.seat, 'd', case when m.round <= r.open or m.seat = me then m.data end) order by m.round, m.seat) from public.table_moves m where m.code = c), '[]'::jsonb))
    from public.table_rooms r where r.code = c);
end $$;

create or replace function public.table_move(p_code text, p_key text, p_moves jsonb) returns boolean
language plpgsql security definer set search_path to '' as $$
declare me smallint := public.table_who(p_code, p_key); c text := upper(p_code); o smallint;
begin
  if me is null or jsonb_typeof(p_moves) <> 'array' or jsonb_array_length(p_moves) > 12 or length(p_moves::text) > 3000 then return false; end if;
  select open into o from public.table_rooms where code = c for update;
  insert into public.table_moves(code, round, seat, data)
    select c, (e->>'r')::smallint, me, e->'d' from jsonb_array_elements(p_moves) e
     where e->'d' is not null and ((e->>'r')::smallint > o or o = 99)
  on conflict (code, round, seat) do update set data = excluded.data;
  return true;
end $$;

/* turn a round over: only the next one, and only once everybody still at the table is in */
create or replace function public.table_open(p_code text, p_key text, p_round integer) returns boolean
language plpgsql security definer set search_path to '' as $$
declare c text := upper(p_code); o smallint;
begin
  if public.table_who(p_code, p_key) is null then return false; end if;
  select open into o from public.table_rooms where code = c for update;
  if o >= p_round then return true; end if;
  if p_round <> o + 1 then return false; end if;
  if not exists (select 1 from public.table_moves where code = c and round = p_round) then return false; end if;
  if exists (select 1 from public.table_seats s where s.code = c and not s.out and not exists (select 1 from public.table_moves m where m.code = c and m.round = p_round and m.seat = s.seat)) then return false; end if;
  update public.table_rooms set open = p_round where code = c;
  return true;
end $$;

/* the shared part. p_v is the version the phone last saw, so two phones never write over each other */
create or replace function public.table_set(p_code text, p_key text, p_v integer, p_state jsonb, p_reset boolean default false) returns boolean
language plpgsql security definer set search_path to '' as $$
declare c text := upper(p_code);
begin
  if public.table_who(p_code, p_key) is null or jsonb_typeof(p_state) <> 'object' or length(p_state::text) > 4000 then return false; end if;
  update public.table_rooms set state = p_state, v = v + 1, open = case when p_reset and open < 99 then 0 else open end where code = c and v = p_v;
  if not found then return false; end if;
  if p_reset then delete from public.table_moves where code = c; end if;
  return true;
end $$;

/* get up yourself, or carry on without somebody whose phone has been gone 20 seconds. They are back in when their phone is */
create or replace function public.table_out(p_code text, p_key text, p_seat integer default null) returns boolean
language plpgsql security definer set search_path to '' as $$
declare me smallint := public.table_who(p_code, p_key);
begin
  if me is null then return false; end if;
  update public.table_seats set out = true where code = upper(p_code)
     and ((p_seat is null and seat = me) or (seat = p_seat and seen_at < now() - interval '20 seconds'));
  return found;
end $$;

revoke all on function public.table_who(text,text) from public, anon, authenticated;
do $$ declare f text; begin
  foreach f in array array['table_join(text,text,text,boolean)','table_create(text,text,text,boolean,boolean)','table_look(text)','table_state(text,text)','table_move(text,text,jsonb)','table_open(text,text,integer)','table_set(text,text,integer,jsonb,boolean)','table_out(text,text,integer)'] loop
    execute 'revoke all on function public.' || f || ' from public';
    execute 'grant execute on function public.' || f || ' to anon, authenticated';
  end loop; end $$;
