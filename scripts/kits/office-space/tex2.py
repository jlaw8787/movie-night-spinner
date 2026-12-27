from tex import *
def extra(a):
    a.shot('inv_top',fx('inset:0;background:#fbfaf6',''),780,176,2)
    a.shot('inv_note',fx('inset:0;background:linear-gradient(180deg,#f3d640,#ffe45c 22%,#ffec7c)',''),780,250,2)
    a.shot('crt',fx('inset:0;background:radial-gradient(ellipse 75% 75% at 50% 46%,#0f3f9a 0,#0a2d74 55%,#061a48 100%)','')+fx('inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.22) 0 2px,transparent 2px 5px)','')+fx('left:0;right:0;top:0;height:46px;background:rgba(190,215,255,.85)',''),820,682,2)
with Art() as a: extra(a)
