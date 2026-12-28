"""Cửa, cửa sổ, đồ đạc của Sentosa, Minato, Lakeside Garden, Hoàng Huy Grand, Diamond Crown (28/12/2026), đọc theo bản vẽ từng căn.
Viết theo mét, bám vào cạnh phòng; mat_bang.py tự đổi ra đơn vị bản vẽ.
  Bám tường: <món> <phòng> <cạnh u/d/l/r> <cách đầu trái|trên> <dài theo tường> [sâu]     vd: bed N1 u 0.5 1.6 2
  Đặt giữa phòng: <món> <phòng> @ <x> <y> <rộng> <cao> [hướng|ghế]                      vd: tb M0 @ 2 1 .9 1.3 l2r2
  ct (bàn trà): ct <phòng> @ x y bán_kính · pl (cây): pl <phòng> @ x y
Phòng: M0 M1.. = khung thông thứ mấy trong 'mo'; N1 = khung đầu của phòng N1, N1.1 = khung thứ hai.
wl = vách mỏng · ke = mặt bếp phụ (không chậu, không bếp nấu) · wx <phòng> <từ> <đến> = cửa sổ trên tường chéo (0..1). Cửa (do), cửa sổ (wi), cửa kính lô gia (gl) tự xuyên hết bề dày tường."""
TL = {'dj-28': 44.5, 'mn-1': 73.8, 'mn-2': 74, 'mn-01': 72.3, 'mn-12a': 80.2, 'mn-14': 87.1}  # m² để tính tỉ lệ khi bản vẽ không ghi (không hiện ra web)
SO = 'pl G1 @ .35 .35;'
DO = {
'st-b4 st-b5': """ws G2 l 1.2 .6 .6;do G2 d .35 .8;gl G1 d .3 2.2;pl G1 @ .3 .4;pl G1 @ .7 .4;pl G1 @ 2.4 .4;
tv M0 l .3 1.9 .4;rug M0 @ .7 .35 1.3 2.1;sofa M0 r .2 2.2 .85;ct M0 @ 1.3 1.35 .35;
kit M2 d 0 2.5 .6;cab M2 d 2.6 .8 .6;tb M2 @ 1.4 .5 1.8 .8 ud3;cab M2 r .5 1.3 .3;
wi N2 u .6 1.6;bed N2 l .65 1.6 2;wd N2 d 0 1.5 .6;do N2 d 1.7 .8;
wi N1 u .3 2;bed N1 r 1.7 1.6 2;wd N1 r 3.95 .6 1.7;wd N1 r 5.3 .6 1.7;cab N1 r .15 1 .5;tv N1 l 1.9 1.3 .25;do N1 l 3.9 .8;
do W2 u .15 .75;bs W2 r .1 .7 .5;wc W2 r .95 .4 .65;sh W2 d 0 1.1 .9;do W1 u .15 .75;bs W1 d .2 .7 .5;wc W1 d 1.1 .4 .65;sh W1 r 0 1.5 .9""",
'st-b3': """kit M0 l 0 2.2 .6;cab M0 l 2.3 .8 .65;cab M0 u 1.85 .8 1.1;tb M0 @ 1.85 1.25 .85 1.3 lr2;cab M0 d .1 1.4 .3;
sofa M2 d 0 2.2 .85;rug M2 @ .1 .7 2 1.5;ct M2 @ 1.1 1.3 .38;tv M2 u .05 2.1 .35;gl M2 r .4 2.2;pl G1 @ .5 .4;pl G1 @ .5 .8;pl G1 @ .5 2.6;
do G2 l .15 .8;ws G2 u 1.75 .6 .6;bed N2 u 1.45 1.6 2;wd N2 l 0 1.4 .6;do N2 l 1.6 .8;wi N2 r .4 1.7;
do W2 r .15 .75;bs W2 u .45 .65 .5;wc W2 d 1.2 .4 .65;sh W2 d 0 .95 .95;sh W1 d 0 1.6 .9;bs W1 l .95 .75 .5;wc W1 l .25 .4 .65;do W1 r .8 .75;
wd N1 d 0 1.8 .6;bed N1 d 2.25 1.6 2;cab N1 d 4.35 1.1 .5;wi N1 r .5 1.8;tv N1 u 2.5 1.1 .25;do N1 u .5 .8""",
'st-a1': """bed N1 u .5 1.6 2;wd N1 r 0 1.6 .6;do N1 r 1.85 .75;wi N1 l .6 1.7;bed M1 u 0 .95 1.9;cab M1 r 1.2 1.4 .5;
sh W2 u 0 1.1 .9;wc W2 r 1.2 .4 .65;bs W2 r 1.85 .7 .5;do W2 d .1 .75;gl G1 r .05 2;ws G1 d .2 .6 .6;pl G1 @ .4 .4;pl G1 @ .4 .8;
tv M0 u .2 2.4 .35;sofa M0 d .3 1.8 .85;rug M0 @ .3 1.1 1.9 1.4;ct M0 @ 1.25 1.65 .35;tb M0 @ 2.75 1.7 .85 1.3 l2r1;kit M0 d 3.75 2.6 .6;cab M0 r .1 1.3 .6;cab M0 u 3.85 .95 .3""",
'st-a2': """bed N1 d .9 1.6 2;wd N1 r 1.05 1.8 .6;do N1 r .1 .8;wi N1 l .6 1.8;bed M1 d 0 .95 1.9;cab M1 r .1 1.4 .45;
do W2 u .15 .75;bs W2 r .3 .75 .5;wc W2 r 1.35 .4 .65;sh W2 d 0 1.1 .95;ws G1 u .15 .6 .6;gl G1 r 1 2;pl G1 @ .4 1.6;pl G1 @ .4 2.6;
sofa M0 u .3 1.8 .85;rug M0 @ .3 .9 2 1.5;ct M0 @ 1.2 1.55 .35;tv M0 d .2 2.6 .35;tb M0 @ 2.8 .1 .9 1.7 lr2;kit M0 u 4.6 2.35 .6;ke M0 r .6 .9 .6;cab M0 r 1.5 .75 .65;cab M0 d 4.1 1.1 .3""",
'st-s1': """kit M0 u 2.1 2.4 .6;cab M0 u 1.35 .7 .65;tb M0 @ 1.85 1.2 .8 .7 lr1;bed M1 d .4 1.6 1.95;tv M1 u .7 1.1 .2;wi M1 l .5 1.8;cab M1 d 2.45 1.1 .5;wd M1 r 1.3 1.55 .55;wl M1 @ 3.7 1.2 .95 .06;
do G1 r .05 .75;ws G1 u 1.1 .6 .6;pl G1 @ .35 .4;do W2 u .1 .75;wc W2 r .15 .4 .65;bs W2 l .95 .65 .5;sh W2 r .95 .85 .85""",
'st-s2': """kit M0 u 0 2.5 .6;cab M0 u 2.6 .7 .65;cab M0 u 3.4 1.35 .35;do G1 l .05 .7;ws G1 u .7 .6 .55;tb M0 @ 3.05 1.38 .9 .72 lr1;cab M0 d 0 1.8 .3;
bed M1 d 2.7 1.6 1.95;tv M1 u 2.95 1.5 .3;wi M1 r .6 1.7;wd M1 l 1.35 1.5 .6;wl M1 @ 0 1.27 1.7 .06;wl M1 @ 1.7 2 .06 .87;cab M1 d .65 1 .4;
sh W2 l 0 1.3 .9;wc W2 d 1.15 .4 .6;bs W2 d 1.7 .7 .5;do W2 u 1.8 .7""",
'st-dk': """bed N2 u .9 1.6 2;wd N2 r 0 1.7 .6;do N2 r 1.95 .8;wi N2 l .6 1.8;bed M2 r 0 .95 1.9;cab M2 r 1.1 1 .55;wi M2 u .3 1.4;cab M2 r 2.3 .75 .75;
sh W2 u 0 1.1 .95;wc W2 r 1.25 .4 .65;bs W2 r 1.95 .75 .5;do W2 d .1 .75;tv M0 u .65 1.4 .3;sofa M1 d .3 1.8 .85;rug M1 @ .3 -.2 1.9 1.4;ct M1 @ 1.15 .4 .33;tb M1 @ 2.65 .1 .8 1.6 l2r1;kit M1 d 3.55 1.6 .6;ke M1 r 0 1 .6;
do N1 r .15 .8;bed N1.1 d 1.85 1.6 2;wd N1.1 r 0 1.65 .6;cab N1.1 d .15 1.2 .55;tv N1 u 2.1 1.2 .2;wi N1 l .35 1.7;do W1 u .15 .75;bs W1 d .2 .7 .5;wc W1 d 1.15 .4 .65;sh W1 r 0 1.5 .9;
gl G1 r .1 1.8;ws G1 d .15 .6 .6;pl G1 @ .4 .4;pl G1 @ .4 .8""",
'st-c1': """kit M0 l 0 3.75 .6;cab M0 l 3.8 .8 .65;cab M0 u 1.7 .9 1.5;tb M0 @ 1.7 1.6 .9 1.75 lr3;wi M0 u .75 2.9;do G2 l .2 .8;ws G2 d 2.1 .6 .6;pl G2 @ 3.3 .5;
tv M1 u .1 2.3 .35;sofa M1 d .1 2.4 .85;rug M1 @ .1 1 2.4 1.7;ct M1 @ 1.3 1.7 .38;gl M1 r .3 2.6;pl G1 @ .5 .4;pl G1 @ .5 .8;pl G1 @ .5 3;cab M2 d 0 1.5 .35;
wd N2 l 0 1.45 .6;do N2 l 1.65 .8;bed N2 u 1.3 1.6 2;cab N2 u 3.4 1.2 .55;wi N2 r .5 1.7;tv N2 d 1.5 1.2 .2;
wd N3 l 1.1 1.45 .6;do N3 l .15 .8;bed N3 d 1.3 1.6 2;cab N3 d 3.4 1.2 .55;wi N3 r .5 1.7;tv N3 u 1.5 1.2 .2;
bs W2 l .2 .75 .5;wc W2 l 1.1 .4 .7;sh W2 d .4 1.2 .95;do W2 r .15 .75;bs W1 l .2 .75 .5;wc W1 l 1.1 .4 .7;sh W1 d 0 1.6 1.4;do W1 r .1 .75;
do N1.1 u .15 .8;bed N1 d 2.35 1.7 2;wd N1 d 1.2 .6 1.9;cab N1 d 4.5 .65 .45;tv N1 u 2.2 2.2 .3;gl N1 r .3 2.6;pl G3 @ .5 .4;pl G3 @ .5 .8;pl G3 @ .5 2.8""",
'st-c3': """kit M0 u 0 3.05 .65;cab M0 u 3.1 .6 1.6;cab M0 u 3.85 2.1 .35;tb M0 @ .1 2.45 1.7 .55 d2;tb M1 @ .6 1.6 .9 2.3 lr4;wi M1 l 1.5 2.5;
sofa M2 @ 1.1 .5 .9 2.4 l;rug M2 @ 1.6 .5 2 2.4;ct M2 @ 2.75 1.7 .4;tv M2 r .5 2.6 .4;gl M2 d 0 3.7;ws G2 d .3 .6 .6;do G2 r 1 .8;
do W2 d .2 .75;bs W2 u .2 .75 .5;wc W2 u 1.15 .4 .65;sh W2 r 0 1.6 .9;wd N2 u 0 1.8 .6;do N2 u 2 .8;bed N2 l 1.5 1.6 2;cab N2 r 1.3 1.8 .5;wi N2 d .6 2;
do N3 u .1 .8;wd N3 u 1.2 1.8 .6;bed N3 r 1.5 1.6 2;cab N3 l 1.3 1.8 .5;wi N3 d .4 2;do N1 l .15 .8;wd N1.2 l 0 1.55 .6;wd N1.2 u .65 2.2 .55;wd N1 u 3.5 1.9 .55;bed N1.1 r .45 1.6 2;tv N1.1 l .4 2.2 .3;gl N1.1 d .5 2.6;
do W1 l .7 .75;bs W1 u .2 .75 .5;wc W1 u 1.15 .4 .65;sh W1 r 0 1.6 1.2;pl G1 @ .4 .45;pl G1 @ .8 .45;pl G1 @ 5.8 .45;pl G3 @ .4 .45;pl G3 @ 3.6 .45""",
'ls-69': """bed N1.1 d 1.2 1.6 2;cab N1.1 d .05 .75 .4;tv N1 u 1.2 1.4 .3;wd N1 r 0 1.55 .6;do W1 l 1.65 .75;do N1 d 3.35 .8;wi N1 l .15 1.9;sh W1 u 0 1.5 .8;wc W1 r 1 .4 .65;bs W1 r 1.75 .7 .5;
bed N2 d .45 1.6 1.95;wd N2.1 r 0 1.8 .5;tv N2 u .6 1.3 .3;do N2 r .15 .8;wi N2 l .8 1.3;do W2 u .95 .75;wc W2 l .15 .4 .65;bs W2 r .85 .7 .5;sh W2 d 0 1 .95;cab M1 u 1.35 1.3 .5;
sofa M0 @ 2.35 .2 .8 1.9 r;tv M0 l .1 1.4 .35;rug M0 @ .75 .2 1.7 2;ct M0 @ 1.55 1.15 .33;kit M0 r .2 2.4 .6;cab M0 r 2.7 .85 .65;tb M0 @ .95 3.75 .85 1.25 lr2;gl M0 u .3 2;do M0 u 3.4 .8;ws G2 l .1 .6 .6;pl G1 @ .35 .4;pl G1 @ .75 .4;pl G1 @ 2.2 .4""",
'ls-668': """wi N1 u .5 2;bed N1 l 1.25 1.6 2;cab N1 l .1 .95 .5;wd N1 d 0 1.5 .55;tv N1 r 1.35 1.4 .3;do N1.1 r .15 .8;do W1 r .15 .75;bs W1 l .1 .7 .5;wc W1 l 1.05 .4 .65;sh W1 d 0 1.5 .85;
wi N2 u .8 1.4;bed N2 r 1.25 1.6 2;cab N2 r .1 .95 .5;wd N2 d 1.2 1.6 .55;tv N2 l 1.35 1.4 .3;do N2 d .1 .8;do W2 u 1.55 .75;bs W2 d 1.7 .7 .5;wc W2 d 1.05 .4 .65;sh W2 l 0 .95 .85;
gl M0 u .5 2.2;sofa M0 r .2 1.8 .8;rug M0 @ .95 .25 1.7 2;ct M0 @ 2 1.15 .33;tv M0 l .5 1.4 .35;tb M0 @ 1.75 3.3 1.4 .8 ud2;kit M0 d 1.4 1.95 .6;cab M0 d .4 .95 .6;cab M1 u 1.8 1.2 .3;ws G1 l .1 .6 .6;pl G1 @ 3 .4;pl G1 @ 2.6 .4""",
'ls-67 ls-68': """gl M0 u .4 2.2;sofa M0 l .2 1.8 .8;rug M0 @ .7 .25 1.7 2;ct M0 @ 1.2 1.15 .33;tv M0 r .5 1.4 .35;tb M0 @ .1 3.3 1.35 .8 ud2;kit M0 d .2 2.3 .6;cab M0 d 2.6 .95 .6;cab M1 u .1 1.2 .3;
wi N2 u .8 1.4;bed N2 l 1.25 1.6 2;cab N2 l .1 .95 .5;tv N2 r 1.35 1.4 .3;wd N2 d .05 1.6 .55;do N2 d 2.1 .8;wi N1 u .2 1.4;bed N1 r 1.35 1.6 2;cab N1 r .1 .95 .45;wd N1 d 1.55 1.5 .5;tv N1 l 1.45 1.4 .3;do N1.1 l .1 .8;
do W1 l .1 .75;bs W1 r .1 .7 .5;wc W1 r 1 .4 .65;sh W1 d 0 1.5 .85;do W2 u .15 .75;bs W2 d .1 .7 .5;wc W2 d 1 .4 .65;sh W2 r .4 1.05 .85;ws G1 r .1 .6 .6;pl G1 @ .35 .4;pl G1 @ .75 .4""",
'ls-658': """bed N1 r 1.35 1.6 2;cab N1 r .1 .95 .45;tv N1 l .9 1.3 .3;wd N1 l 3 1.4 .6;wi N1 u .9 1.3;wi N1 l 2.25 .7;do N1 r 3.6 .8;bed N2 r 1.2 1.6 2;tv N2 l 1.2 1.2 .3;wi N2 u .8 1.4;do N2 d .1 .8;
gl M0 u .3 2.2;sofa M0 r .5 1.9 .85;rug M0 @ .5 .5 1.7 2.1;ct M0 @ 1.35 1.45 .35;tv M0 l .5 1.5 .35;tb M0 @ .65 4.1 1.5 .9 ud2;wl M0 @ 0 3.45 .07 2.45;kit M2 r .05 2.35 .55;ke M2 l .1 1.45 .5;
bs W1 l .1 .9 .5;wc W1 l 1.15 .4 .65;sh W1 d 0 1.8 .8;do W1 u .95 .75;do W2 u 1.7 .75;sh W2 l 0 1.4 1;wc W2 d 1.25 .4 .65;bs W2 d 1.85 .75 .5;ws G2 l .15 .6 .6;do G2 r .1 .75;pl G1 @ .35 .4;pl G1 @ .75 .4;pl G1 @ 2.5 .4""",
'ls-919': """sh W3 u 0 1.3 .9;wc W3 l 1.1 .4 .65;bs W3 d .05 .75 .5;do W3 r 1.5 .75;do S d .35 .9;do S r .25 .85;wd N3 u 0 1.4 .55;bed N3 l 1.25 1.6 2;kit N3.1 r 0 1.1 .5;cab N3 r .05 .75 .55;gl N3 d .4 2.3;
kit M0 u 2.9 3 .65;cab M0 u 5.95 .75 .65;tb M0 @ 2.6 1.55 2.3 .95 ud4lr1;cab M0 l 1.6 1.8 .4;sofa M1 l .3 1.7 .85;rug M1 @ .3 .1 2.3 2.1;ct M1 @ 1.6 1.15 .35;tv M1 r .5 1.4 .3;gl M1 d .4 2.3;
do N2 u 1.7 .8;wd N2 r 0 1.7 .55;bed N2 l 1.2 1.6 2;wi N2 d 1 1.4;do N1 l .1 .8;wd N1 r .1 1.7 .55;bed N1 l 1.8 1.6 2;tv N1 r 2.2 1.2 .3;wi N1 d .8 1.5;
do W1 d .05 .7;do W2 l 1.55 .75;sh W2 u 0 1.1 .95;wc W2 r 1.1 .4 .65;bs W2 d .55 .8 .5;sh W1 u 0 1.6 .95;wc W1 r 1.1 .4 .65;bs W1 r 1.65 .7 .5;ws G1 l .1 .6 .6;pl G1 @ 2.8 .5;pl G2 @ .4 .5;pl G2 @ .8 .5;pl G2 @ 2.7 .5""",
'ls-952': """do G2 r .1 .8;pl G2 @ .4 .5;kit M1 d 0 2.85 .6;cab M2 u .1 1.6 .4;do S d 1 .85;do S l .5 .8;
sh W1 l 0 1.65 .95;wc W1 u 1.25 .4 .65;bs W1 u 1.9 .85 .5;do W1 d 2.2 .75;sh W2 l 0 1.4 .95;wc W2 u 1.2 .4 .65;bs W2 u 1.8 .8 .5;do W2 d 1.95 .75;
wd N1 u 0 2 .6;bed N1 l 1.3 1.6 2;wi N1 d .8 1.5;do N1.1 r .1 .8;do N2 u 2.3 .8;wd N2 u 0 1.9 .6;bed N2 l 1.15 1.6 2;wi N2 d .9 1.5;
tb M3 @ 1.9 .75 1.5 .85 ud2;sofa M5 r .1 1.7 .85;rug M5 @ .6 .05 1.7 2;ct M5 @ 1.5 1.05 .33;tv M5 l .5 1.3 .3;gl M5 d .5 2.1;
kit N3 l .3 1.8 .5;wd N3.1 u 0 1.5 .55;bed N3.1 r .95 1.6 2.05;gl N3 d .7 2.2;do W3 l 1.6 .75;sh W3 u 0 1 1;wc W3 r 1.2 .4 .65;bs W3 d .5 .9 .5;ws G1 r .1 .6 .6;pl G1 @ .4 .45;pl G1 @ .8 .45;ws G3 l .1 .6 .6;pl G3 @ 2.5 .5""",
'hg-547': """kit M0 l .9 1.77 .6;ke M1 d 0 1.85 .6;tb M0 @ 2.3 .3 .75 1.2 lr2;sofa M0 d 3.35 2 .85;rug M0 @ 3.4 .7 2.3 1.7;ct M0 @ 4.4 1.35 .35;tv M0 u 3.6 1.7 .3;gl M0 r .4 2.3;pl G1 @ .4 .4;pl G1 @ .4 .8;pl G1 @ .4 2.7;
do W2 r .95 .75;wc W2 u .95 .4 .65;bs W2 l .9 .8 .5;sh W2 l 0 .85 .85;do N1 l .1 .8;bed N1 d .7 1.6 2;wd N1 l .95 2 .6;tv N1 u 1.1 1.8 .3;wi N1 r .6 1.7;
do N2 u 2.05 .8;wd N2 u 0 1.8 .55;bed N2 l 1.05 1.5 1.9;wi N2 r 1.45 .9;do W1 u 1.15 .7;sh W1 l 0 1.6 .9;wc W1 d 1.2 .4 .65;bs W1 r .4 .8 .5;ws G2 u .1 .6 .6""",
'hg-63': """tb M0 @ 1.7 .3 .75 1.2 lr2;sofa M0 u 3.3 2 .85;rug M0 @ 3.4 .75 2.2 1.6;ct M0 @ 4.4 1.5 .35;tv M0 d 3.3 1.8 .3;kit M0 l 1.2 2.35 .6;ke M1 d .6 1 .6;gl M0 r .5 2.4;pl G1 @ .45 .4;pl G1 @ .45 .8;pl G1 @ .45 3;
do W2 r .1 .75;wc W2 l .2 .4 .65;sh W2 l .9 .9 .9;bs W2 d 1 .75 .5;do W1 r .95 .75;sh W1 l 0 .9 .9;wc W1 l 1.2 .4 .65;bs W1 u .95 .8 .5;
do N2 l .1 .8;wd N2 l 1.1 1.85 .6;bed N2 d 1.5 1.6 2;tv N2 u 1.6 1.4 .3;wi N2 r .6 1.7;do N1 u .1 .8;wd N1 l 1.3 1.85 .6;bed N1 d 1.5 1.6 2;tv N1 u 1.6 1.4 .3;gl N1 r .5 2.2;ws G2 d .15 .6 .6;pl G2 @ .45 .4""",
'hg-51': """bed N1 u .4 1.6 2;cab N1 u 2.35 .6 .45;wd N1 r 0 1.95 .55;wi N1 l .6 1.7;do N1 r 2.05 .75;do W2 d .1 .75;bs W2 u .15 .8 .5;wc W2 u 1.2 .4 .65;sh W2 r 0 1.5 .85;
bed NP d .4 1.15 1.95;wd NP u 0 1.65 .5;do NP l .6 .75;kit M0 u .1 3.4 .6;wl M2 @ 0 0 2.9 .1;sofa M2 @ .45 .12 2.1 .85 u;rug M2 @ .4 .85 2.3 1.6;ct M2 @ 1.5 1.55 .35;tv M2 d .7 1.4 .3;tb M2 @ 3.95 .5 1.4 .8 ud2;cab M2 d 4.1 1.3 .3;gl M2 l .4 2.2;ws G1 u .1 .6 .6;pl G1 @ .4 2.4;pl G1 @ .4 2""",
'hg-62': """bed N2 u 1.2 1.6 2;wd N2 l 0 1.6 .6;do N2 l 1.8 .8;wi N2 r .6 1.5;sh W2 u 0 1.3 .9;wc W2 l 1.1 .4 .65;bs W2 l 1.8 .75 .5;do W2 r 1.6 .75;kit M2 u .1 2.35 .6;
tb M1 @ .15 .45 1.3 .75 ud2;sofa M1 l 2.1 1.9 .85;rug M1 @ .5 1.9 1.7 2.2;ct M1 @ 1.5 3 .35;tv M1 r 2.2 1.6 .3;gl M1 d .4 2.1;do N1.1 u .1 .8;wd N1 l .1 1.7 .5;bed N1 d .75 1.6 2;wi N1 r .9 1.5;
do W1 l .5 .75;wc W1 r .75 .4 .65;bs W1 d .6 .75 .5;sh W1 u .9 .9 .7;ws G2 d .3 .6 .6;do G2 l .35 .8;pl G1 @ .4 .45;pl G1 @ .8 .45;pl G1 @ 2.5 .45""",
'dj-28': """cab M0 l 1.35 .85 .65;kit M0 d .7 2.6 .55;tb M0 @ 2.55 .75 .75 1.1 lr1;sofa M0 d 4.2 2.4 .8;rug M0 @ 4.2 .6 2.4 1.6;ct M0 @ 5.4 1.25 .38;tv M0 u 4.6 1.9 .3;gl M0 r .3 2.2;
bed M1 l 0 1 1.95;cab M1 l 1.35 1.2 .5;sh W2 u .5 1.4 .85;wc W2 l .95 .4 .65;bs W2 l 1.6 .8 .5;do W2 d 1 .75;do N1 l 1.8 .8;wd N1 l 0 1.6 .55;bed N1 u 1.4 1.7 2;tv N1 d 1.3 1.9 .3;wi N1 r .4 1.9;pl G1 @ .45 .4;pl G1 @ .45 .8;pl G1 @ .45 2.4""",
'dj-24': """sofa M0 u .2 2.2 .8;rug M0 @ .3 .8 2.2 1.8;ct M0 @ 1.4 1.65 .4;tv M0 d .3 1.8 .3;tb M0 @ 3.1 1.45 1.3 .95 ud2;kit M0 u 3.2 2.75 .6;ke M0 r .6 .9 .6;cab M0 r 1.55 .85 .7;gl M0 l .4 2.8;do W2 d .1 .75;bs W2 u .1 .8 .5;sh W2 r 0 .95 1;wc W2 r 1.2 .4 .7;
do N1 u 3.3 .8;bed N1 d .9 1.7 2;wd N1 r 1.5 1.7 .55;tv N1 u .5 2.4 .3;wi N1 l .4 2.4;do W1 l .1 .75;bs W1 r .2 .8 .5;wc W1 r 1.35 .4 .7;sh W1 d 0 1.7 .95;
do N2 u .1 .8;wd N2 u 1 1.4 .6;bed N2 r 1.5 1.65 2;tv N2 l 1.6 1.4 .2;do N2 l 3.55 .75;pl G1 @ .5 .4;pl G1 @ .5 .8;pl G1 @ .5 3.3;pl G2 @ .4 .5;pl G2 @ .8 .5""",
'mn-1': """cab N1 l .05 .9 .5;bed N1 l 1.2 1.6 2;wd N1 d 0 1.8 .55;do N1 d 2.02 .75;wi N1 u .8 1.5;do W1 r .15 .75;bs W1 l .1 .8 .5;wc W1 l 1.1 .4 .65;sh W1 d .3 1.5 1;
wi N2 u .3 1.5;bed N2 u .02 1.15 1.95;cab N2 u 1.25 .95 .5;wd N2 l 3 1.5 .55;do N2 d 1.3 .8;do W2 u 1.1 .75;wc W2 l .3 .4 .65;sh W2 d 0 1.05 1;bs W2 d 1.25 .75 .5;
gl M0 u .4 2;sofa M0 l .3 2 .8;rug M0 @ .7 .3 1.6 2;ct M0 @ 1.2 1.3 .35;tv M0 r .4 1.9 .35;kit M3 d 3.1 2.5 .6;cab M3 d 2.15 .85 .65;cab M3 l .1 1.7 .35;tb M2 @ 5.4 .3 1.6 .8 ud2;ws G2 u .3 .6 .6;do G2 d .2 .8;pl G1 @ .4 .5;pl G1 @ .8 .5;pl G1 @ 2.3 .5""",
'mn-2': """gl N1 u .6 2;bed N1 l .65 1.6 2;wd N1 l 2.6 1.2 .6;tv N1 r .4 1.8 .3;do N1 r 3 .8;sh W1 d 0 1.6 .9;wc W1 l 1.3 .4 .65;bs W1 l .3 .8 .5;do W1 u .85 .7;sh W2 d 0 1.5 .9;wc W2 l 1.3 .4 .65;bs W2 l .3 .8 .5;do W2 r .15 .75;
do N2 l .1 .8;bed N2 d 1.2 1.6 2;wd N2 r .9 1.5 .55;tv N2 u 1.2 1.4 .2;cab M1 r 1.2 1.3 .3;cab M0 d 1.7 .9 .65;kit M0 d 2.65 2.3 .6;ke M0 r 3.8 .5 .6;tb M0 @ 2.2 2.8 1 .95 ud1lr1;
sofa M0 l .3 2.4 .85;rug M0 @ .7 .3 2.2 2.3;ct M0 @ 1.7 1.45 .4;tv M0 r .4 2 .35;do M0 r 2.6 .8;wi M0 u .6 3.6;ws G2 u .2 .6 .6;pl G1 @ .4 .45;pl G1 @ .8 .45;pl G1 @ 3 .45""",
'mn-01': """ke M0 u 0 1.45 .6;cab M0 u 1.5 .8 .65;kit M0 l .6 1.6 .6;cab M0 d 0 1.4 .35;tb M0 @ 1.75 1.6 .8 1.2 lr2;sofa M1 u .9 1.8 .8;rug M1 @ .8 .7 2 1.4;ct M1 @ 1.8 1.25 .35;tv M1 d .9 1.6 .3;gl M1 r .2 2.1;do G2 l .15 .8;ws G2 u 3.3 .6 .6;
do W2 r .1 .75;bs W2 l .1 .8 .5;wc W2 l 1.1 .4 .65;sh W2 d 0 1.5 .85;bed N2 u 1.25 1.6 1.9;wx N2 .1 .85;wd N2 u 0 1.1 .5;cab N2 u 3.3 1.2 .45;do N2 l 1.4 .75;
bs W1 u .2 .7 .45;wc W1 u 1.1 .4 .65;sh W1 u 1.75 .9 .8;do W1 l .6 .7;do N1 u 1.62 .85;wx N1 .08 .92;wd N1 u 0 1.5 .5;bed N1 l 1.2 1.6 2;cab N1 l 3.15 .9 .5;pl G1 @ .5 .4;pl G1 @ .5 .8""",
'mn-12a': """sofa M0 l .15 2.5 .85;rug M0 @ .7 .3 2.2 2.2;ct M0 @ 1.7 1.4 .4;tv M0 r .3 2.2 .35;tb M0 @ 1.7 3.2 .95 1.2 lr2;wi M0 u .6 3.4;do M0 l 3.1 .8;ws G2 r .5 .6 .6;pl G2 @ 1.9 2.6;
wl M1 @ 0 0 2.1 .1;cab M1 u 1.25 .8 .7;kit M1 l .8 2.3 .6;ke M1 d .6 1.1 .6;do N2 u 3.1 .8;bed N2 d 1.45 1.5 1.95;wd N2 r 1.2 1.6 .55;cab N2 l .8 1.6 .5;wi N2 l .6 1.6;
bed N1 r .5 1.6 2;wd N1 r 2.55 1.3 .55;tv N1 l .3 2 .3;gl N1 u .7 1.9;do N1 l 2.9 .8;do W2 l .1 .75;bs W2 r .4 .75 .5;wc W2 r 1.3 .4 .65;sh W2 d 0 1.6 .9;do W1 u .2 .75;bs W1 r .4 .7 .5;wc W1 r 1.3 .4 .65;sh W1 d 0 1.6 .9;pl G1 @ .4 .45;pl G1 @ 2.9 .45""",
'mn-14': """do W2 r .1 .75;sh W2 l 0 1.55 .9;wc W2 d 1.2 .4 .65;bs W2 d 1.8 .85 .5;do N2 r .15 .8;wd N2 l .1 1.9 .6;bed N2 l 2.55 1.6 2;tv N2 r 2.6 1.5 .3;gl N2 d .4 2;
wl M1 @ 0 0 .08 1.9;cab M0 r 0 1.75 .42;kit M1 u .7 2.4 .6;ke M1 l .6 1.2 .6;cab M1 u 3.2 .9 .65;tb M0 @ 1.75 2.35 .85 1.75 lr3;sofa M2 r 1.5 2.5 .85;rug M2 @ -.2 1.6 2.4 2.3;ct M2 @ .95 2.75 .4;tv M0 l 4.3 2 .3;gl M0 d .9 2.8;
do W1 d .1 .75;bs W1 r 1.75 .8 .5;wc W1 r 1.05 .4 .65;sh W1 u 0 1.7 .9;do N1 u .1 .8;wd N1 r .1 1.7 .55;bed N1 r 2.3 1.6 2;tv N1 l 2.4 1.5 .3;wi N1 d .6 1.9;pl G1 @ .4 .45;pl G1 @ .8 .45;pl G1 @ 4.4 .45;pl G2 @ .4 .7;ws G2 r .2 .6 .6""",
}

def nap(T, FU):
    """Đổi DO sang dạng FU của mat_bang.py; báo món nào lọt ra ngoài phòng hoặc chồng nhau."""
    loi = []
    for ids, txt in DO.items():
        for id in ids.split():
            o = T[id]; allr = list(o['mo'])
            bb = lambda p: (min(a for a, b in p), min(b for a, b in p), max(a for a, b in p), max(b for a, b in p))
            for v in o['r'].values(): allr += [bb(v[1:])] if v[0] == 'P' else v
            ar = sum((r[2]-r[0])*(r[3]-r[1]) for r in allr); dt = o['dt'] or TL[id]; k = (ar/dt)**.5; W = 11/(760/ar**.5)
            def phong(n):
                if n[0] == 'M' and n[1:].isdigit(): return o['mo'][int(n[1:])]
                a, _, i = n.partition('.'); v = o['r'][a]
                return bb(v[1:]) if v[0] == 'P' else v[int(i or 0)]
            L = []; san = []
            for x in txt.replace('\n', '').split(';'):
                q = x.split()
                if not q: continue
                m = q[0]; r = phong(q[1])
                if m == 'wx':
                    p = o['r'][q[1]][1:]; (ax, ay), (bx, by) = max(((p[i], p[(i+1) % len(p)]) for i in range(len(p)) if p[i][0] != p[(i+1) % len(p)][0] and p[i][1] != p[(i+1) % len(p)][1]), key=lambda e: abs(e[0][0]-e[1][0]))
                    L.append((m, [ax+(bx-ax)*t if j == 0 else ay+(by-ay)*t for t in map(float, q[2:4]) for j in (0, 1)], '')); continue
                if q[2] == '@':
                    a = [float(v)*k for v in q[3:7] if v.replace('.', '').replace('-', '').isdigit()]; X, Y = r[0]+a[0], r[1]+a[1]
                    if m in ('ct', 'pl'): L.append((m, [X, Y]+a[2:], '')); continue
                    R = [X, Y, X+a[2], Y+a[3]]; L.append((m, R, q[7] if len(q) > 7 else ''))
                else:
                    c = q[2]; f, d = float(q[3])*k, float(q[4])*k; s = float(q[5])*k if len(q) > 5 else 0
                    cua = m in ('do', 'wi', 'gl')
                    if cua:   # xuyên tường tới phòng bên kia
                        g = W
                        for t in range(1, int(.42*k)+2):
                            px, py = {'u': (r[0]+f+d/2, r[1]-t), 'd': (r[0]+f+d/2, r[3]+t), 'l': (r[0]-t, r[1]+f+d/2), 'r': (r[2]+t, r[1]+f+d/2)}[c]
                            if any(z[0] <= px <= z[2] and z[1] <= py <= z[3] for z in allr): g = t; break
                        else:
                            if m == 'do': loi.append((id, x, 'cửa không thông phòng nào'))
                        R = {'u': [r[0]+f, r[1]-g, r[0]+f+d, r[1]], 'd': [r[0]+f, r[3], r[0]+f+d, r[3]+g], 'l': [r[0]-g, r[1]+f, r[0], r[1]+f+d], 'r': [r[2], r[1]+f, r[2]+g, r[1]+f+d]}[c]
                        e = .02*k; R = [R[0]-e, R[1], R[2]+e, R[3]] if c in 'lr' else [R[0], R[1]-e, R[2], R[3]+e]
                    else:
                        e = .02*k
                        R = {'u': [r[0]+f, r[1]+e, r[0]+f+d, r[1]+e+s], 'd': [r[0]+f, r[3]-e-s, r[0]+f+d, r[3]-e], 'l': [r[0]+e, r[1]+f, r[0]+e+s, r[1]+f+d], 'r': [r[2]-e-s, r[1]+f, r[2]-e, r[1]+f+d]}[c]
                    L.append((m, R, {'u': 'd', 'd': 'u', 'l': 'r', 'r': 'l'}[c] if m in ('kit', 'ke') else c))
                if m not in ('do', 'wi', 'gl', 'rug', 'wl', 'wx'): san.append((x, L[-1][1]))
            for i, (x, a) in enumerate(san):
                n = 0
                for p in range(9):
                    for q in range(9):
                        X, Y = a[0]+(a[2]-a[0])*(p+.5)/9, a[1]+(a[3]-a[1])*(q+.5)/9
                        n += any(z[0]-1 <= X <= z[2]+1 and z[1]-1 <= Y <= z[3]+1 for z in allr)
                if n < 78: loi.append((id, x, 'ra ngoài phòng %d%%' % (100-n*100/81)))
                for y, b in san[:i]:
                    ox = min(a[2], b[2])-max(a[0], b[0]); oy = min(a[3], b[3])-max(a[1], b[1])
                    if ox > .07*k and oy > .07*k and not ({x.split()[0], y.split()[0]} <= {'kit', 'ke'}): loi.append((id, x, 'chồng '+y))
            for m, a, d in L:   # cửa đi bị đồ chắn
                if m != 'do': continue
                h = .45*k; z = (a[0]+.1*k, a[1]-h, a[2]-.1*k, a[3]+h) if a[2]-a[0] > a[3]-a[1] else (a[0]-h, a[1]+.1*k, a[2]+h, a[3]-.1*k)
                for y, b in san:
                    if min(z[2], b[2])-max(z[0], b[0]) > .05*k and min(z[3], b[3])-max(z[1], b[1]) > .05*k and not y.startswith('sh'): loi.append((id, y, 'chắn cửa'))
            FU[id] = (L, [tuple(n) for n in o['nhan']])
    return loi
