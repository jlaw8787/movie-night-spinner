"""Galaxy Video aisles from TMDB genres (data/film-genres.json) plus a few food themes. Writes aisles.js."""
import json,os,re,collections
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=json.load(open(os.path.join(ROOT,'data/film-genres.json')))
TH={f"{f['title']} ({f['year']})":f['theme'] for f in json.load(open(os.path.join(ROOT,'data/films.json')))}
# hand checked: comedy-led capers and buddy cop films the genre order files under Crime (review 2, 3 Nov 2026)
OVERRIDE={'22 Jump Street (2014)':'Action and cops','48 Hrs. (1982)':'Action and cops','Hot Fuzz (2007)':'Action and cops',
  'Kingsman: The Secret Service (2014)':'Action and cops','Rumble in the Bronx (1995)':'Action and cops',
  'Ace Ventura: When Nature Calls (1995)':'Comedy and teen'}
# put on the shelf a customer would walk to (1 Jan 2027): series stay together, Bond with the action, Star Wars with the sci-fi, comedies out of Romance
SHELF={
  'Comedy and teen':['A Night at the Roxbury (1998)', 'American Pie (1999)', 'Better Off Dead (1985)', 'Car Wash (1976)', 'Clueless (1995)', 'Coming to America (1988)', 'Fast Times at Ridgemont High (1982)', 'Groundhog Day (1993)', 'Hall Pass (2011)', 'I Love You, Man (2009)', 'Juno (2007)', 'Julie & Julia (2009)', 'Mallrats (1995)', 'Meet the Fockers (2004)', 'Meet the Parents (2000)', 'Mr. Deeds (2002)', 'Pitch Perfect (2012)', 'The 40-Year-Old Virgin (2005)', 'Knocked Up (2007)', "There's Something About Mary (1998)", 'Wedding Crashers (2005)', 'Bridesmaids (2011)', 'Tootsie (1982)', 'The Money Pit (1986)', 'The Nutty Professor (1996)', 'Some Like It Hot (1959)', 'Bull Durham (1988)', 'Hot Shots! (1991)', 'Hot Shots! Part Deux (1993)', 'Ghostbusters (2016)', 'Ghostbusters: Afterlife (2021)', 'Ghostbusters: Frozen Empire (2024)', 'MacGruber (2010)', 'Pineapple Express (2008)', 'Screwed (2000)', 'Stripes (1981)', 'This Is the End (2013)', 'Dragnet (1987)', 'Turner & Hooch (1989)', 'Spy (2015)', 'Father of the Bride (1991)', 'Good Burger (1997)', "The 'Burbs (1989)", 'Eurovision Song Contest: The Story of Fire Saga (2020)', 'Mean Girls (2004)', 'The Devil Wears Prada (2006)', 'Beetlejuice (1988)', 'Big (1988)', "Bill & Ted's Excellent Adventure (1989)", 'Bruce Almighty (2003)', 'Dogma (1999)', "Dude, Where's My Car? (2000)", 'Last Holiday (2006)', 'Monty Python and the Holy Grail (1975)', 'Hot Tub Time Machine (2010)', 'The Mask (1994)'],
  'Drama':['Big Night (1996)', 'Cinderella Man (2005)', 'Forrest Gump (1994)', 'Purple Rain (1984)', 'A Star Is Born (2018)', 'Walk the Line (2005)', 'Lost in Translation (2003)', 'Rear Window (1954)', 'The Shawshank Redemption (1994)', 'Thelma & Louise (1991)', 'Wall Street (1987)', 'The Wolf of Wall Street (2013)', 'Boyz n the Hood (1991)', 'Cruella (2021)', 'The Truman Show (1998)', 'The Terminal (2004)', 'Soul Food (1997)', 'The Farewell (2019)', 'Cast Away (2000)', 'The Green Mile (1999)'],
  'Action and cops':['Crouching Tiger, Hidden Dragon (2000)', 'Casino Royale (2006)', 'Dr. No (1962)', 'GoldenEye (1995)', 'Goldfinger (1964)', 'Thunderball (1965)', 'The Spy Who Loved Me (1977)', 'Mission: Impossible (1996)', 'Mission: Impossible 2 (2000)', 'Beverly Hills Cop (1984)', 'Running Scared (1986)', 'Demolition Man (1993)', 'Premium Rush (2012)', 'The Great Escape (1963)', 'Last Action Hero (1993)', 'Inglourious Basterds (2009)'],
  'Sci-fi':['Alien (1979)', 'Alien 3 (1992)', 'Alien: Resurrection (1997)', 'Alien: Romulus (2024)', 'Aliens (1986)', 'Prometheus (2012)', 'Avatar: The Way of Water (2022)', 'Everything Everywhere All at Once (2022)', 'Escape from New York (1981)', 'Independence Day (1996)', 'Men in Black (1997)', 'Men in Black II (2002)', 'Men in Black 3 (2012)', 'RoboCop (1987)', 'The Terminator (1984)', 'Terminator 2: Judgment Day (1991)', 'Total Recall (1990)', 'The Matrix Reloaded (2003)', 'The Matrix Revolutions (2003)', 'Rogue One: A Star Wars Story (2016)', 'Arrival (2016)', 'I Am Legend (2007)', 'Back to the Future (1985)', 'Back to the Future Part II (1989)', 'Back to the Future Part III (1990)', 'Interstellar (2014)', 'Jurassic Park III (2001)', 'The Lost World: Jurassic Park (1997)', 'Ready Player One (2018)', 'Starship Troopers (1997)', 'Tron: Legacy (2010)', 'Star Wars (1977)', 'The Empire Strikes Back (1980)', 'Return of the Jedi (1983)', 'Star Wars: Episode I - The Phantom Menace (1999)', 'Star Wars: Episode II - Attack of the Clones (2002)', 'Star Wars: Episode III - Revenge of the Sith (2005)', 'Star Wars: The Force Awakens (2015)', 'Star Wars: The Last Jedi (2017)', 'Star Wars: The Rise of Skywalker (2019)', 'Mars Attacks! (1996)'],
  'Fantasy and adventure':['Romancing the Stone (1984)', 'The Hobbit: The Battle of the Five Armies (2014)', 'The Lost City (2022)', 'The Mask of Zorro (1998)', 'Time Bandits (1981)', 'Labyrinth (1986)'],
  'Crime and mob':["Prizzi's Honor (1985)", 'Scarface (1983)', 'The Pope of Greenwich Village (1984)', 'True Romance (1993)', 'Lock, Stock and Two Smoking Barrels (1998)', 'Get Shorty (1995)', 'Glass Onion: A Knives Out Mystery (2022)', 'Knives Out (2019)', 'The Sting (1973)'],
  'Romance':['The Bodyguard (1992)', 'Ghost (1990)'],
  'Horror':['Misery (1990)', 'The Sixth Sense (1999)', 'Gremlins (1984)'],
  'Superheroes':['Batman Returns (1992)'],
  'Musicals':['Wicked: For Good (2025)'],
  'Family':['Inspector Gadget (1999)', 'Pokémon Detective Pikachu (2019)', 'Teenage Mutant Ninja Turtles (1990)', 'Teenage Mutant Ninja Turtles II: The Secret of the Ooze (1991)', 'Teenage Mutant Ninja Turtles III (1993)', 'The Karate Kid (1984)', 'The Addams Family (1991)', 'Paddington (2014)', 'Paddington 2 (2017)', 'Paddington in Peru (2024)', 'The Incredibles (2004)', 'Small Soldiers (1998)', 'The Mighty Ducks (1992)', 'Scooby-Doo (2002)', 'Casper (1995)', 'Charlie and the Chocolate Factory (2005)', 'The Flintstones (1994)', 'George of the Jungle (1997)', 'Hocus Pocus (1993)', 'Hocus Pocus 2 (2022)', 'Honey, I Shrunk the Kids (1989)', 'Muppet Treasure Island (1996)', 'Aladdin (2019)', 'Home Alone (1990)', 'Home Alone 2: Lost in New York (1992)', 'The Nightmare Before Christmas (1993)'],
  'Aussie and Kiwi':['Phar Lap (1983)', 'Storm Boy (1976)', 'Top End Wedding (2019)', 'What We Do in the Shadows (2014)', 'The Babadook (2014)', 'Hunt for the Wilderpeople (2016)', 'The Man from Snowy River (1982)'],
}
OVERRIDE.update({f:a for a,l in SHELF.items() for f in l})
# films where the songs carry the story, live action (animated musicals stay in Family where kids look for them) (Josh, 4 Nov 2026)
MUSICALS={'Annie (1982)','Chicago (2002)','Chitty Chitty Bang Bang (1968)','Dreamgirls (2006)','Easter Parade (1948)','Enchanted (2007)',
  'Fiddler on the Roof (1971)','Grease (1978)','Hairspray (2007)','Into the Woods (2014)','La La Land (2016)','Les Misérables (2012)',
  'Little Shop of Horrors (1986)','Mamma Mia! (2008)','Mamma Mia! Here We Go Again (2018)','Mary Poppins (1964)','Mary Poppins Returns (2018)',
  'Moulin Rouge! (2001)','My Fair Lady (1964)','Newsies (1992)','Oliver! (1968)','Rent (2005)','Rocketman (2019)',"Singin' in the Rain (1952)",
  'Sister Act (1992)','The Blues Brothers (1980)','The Greatest Showman (2017)','The Muppets Take Manhattan (1984)','The Muppets (2011)',
  'The Phantom of the Opera (2004)','The Rocky Horror Picture Show (1975)','The Sound of Music (1965)','The Wizard of Oz (1939)',
  'West Side Story (1961)','Wicked (2024)','Willy Wonka & the Chocolate Factory (1971)'}
def aisle(fid,g,th):
  if fid in OVERRIDE:return OVERRIDE[fid]
  if th=='xmas':return 'Christmas'
  if fid in MUSICALS:return 'Musicals'
  if th=='hero':return 'Superheroes'
  if 'Animation' in g or 'Family' in g[:2]:return 'Family'
  if 'Horror' in g:return 'Horror'
  if 'Western' in g:return 'Westerns'
  if th=='aussie':return 'Aussie and Kiwi'
  p=g[0] if g else 'Drama';top=g[:2]
  if p=='Science Fiction':return 'Sci-fi'
  if p=='Crime':return 'Crime and mob'
  if p=='Comedy':return 'Romance' if 'Romance' in g else 'Comedy and teen'
  if p=='Romance':return 'Romance'
  if p in('Adventure','Fantasy'):return 'Sci-fi' if 'Science Fiction' in top else 'Fantasy and adventure'
  if p in('Action','Thriller'):
    if 'Science Fiction' in top:return 'Sci-fi'
    if 'Crime' in top and p=='Thriller':return 'Crime and mob'
    return 'Action and cops'
  if 'Crime' in g:return 'Crime and mob'
  if 'Romance' in g:return 'Romance'
  return 'Drama'
out={}
assert not [f for f in OVERRIDE if f not in G],'unknown film in OVERRIDE'
for fid,g in G.items():out[fid]=aisle(fid,g,TH.get(fid,''))
miss=[f for f in G if f not in TH]
open(os.path.join(ROOT,'aisles.js'),'w').write('/* Galaxy Video aisles, by TMDB genre (scripts/build-aisles.py). */\nconst FILM_AISLE='+json.dumps(out,separators=(',',':'),sort_keys=True)+';\n')
print('films',len(out),'no theme found',len(miss),miss[:3]);print(collections.Counter(out.values()).most_common())
for k in ['Ghostbusters (1984)','Crocodile Dundee (1986)','Rush Hour 2 (2001)','The Godfather (1972)','Home Alone (1990)','Speed (1994)','Clueless (1995)','Alien (1979)','Wall Street (1987)','Men in Black (1997)']:print(' ',k,'->',out.get(k))
