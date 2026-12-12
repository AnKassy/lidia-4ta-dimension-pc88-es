#!/usr/bin/env python3
"""Parche de traducción al español de YSL.d88 (NEC PC-8801) — un solo archivo.

Uso:
    python3 parche_YSL_es.py YSL.d88                 # crea YSL_es.d88 junto al original
    python3 parche_YSL_es.py YSL.d88 salida.d88      # nombre de salida a elegir
    python3 parche_YSL_es.py --info                  # muestra las claves y qué hace el parche

Solo necesita Python 3.6+ (biblioteca estándar). No modifica el original.
Comprueba que el original es el disco correcto (tamaño, CRC32 y SHA-256) y que el resultado
sale exactamente como se publicó. Si el original ya está parcheado, lo avisa.
"""
import base64
import hashlib
import lzma
import struct
import sys
import zlib

TAMANO = 348848
ORIG = {"crc32": 0xaefaeebb, "sha256": "8f0eda442e9000a4b292ccd5a039dc34f483303356397d435836b86b040c95f1"}
DEST = {"crc32": 0xd7e31a86, "sha256": "5ed34b73e33ad3284c9d907368de5c94aa854e6e41ebae2d3265f2bfed7966f9"}
CLAVES = "BERMUDAS (LDA-1B -> LDA-2A), 5D (LDA-2B -> LDA-3A), TOPIA (LDA-3B -> LDA-4A)"
REGISTROS = 417

_PARCHE = """
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;V8gv%3T0ZfIJuc5ZLfn0kLU=5;x_7fxk3hBfB-&ix%#~Q{Z&KL-
MO6^CUH)F5r@8^mLv*DQ|2rvR!KoZNC5ePO)JSdlmvEnJ_joP?=59w5+R-xy5~vuyaRO4ELmauC~ZwM+Xm%Uk0VK-c-av5&YUs9e
Le1p^j+bV!v5M`TOAM^jA))Uk0X#Q(^CPaNgF^+&xIMQaF^w-
rsDVBZFBkhnORzb8TgO&Vy#V{iFOOAOaH!y3AdGO0|$vN=x_NYb1mcq;~W-
yO;qfPe57LgFSz=y1Xj$qDuJ35mH9Tzt}uyi*|jtFICjd3A^rIB?CfhXgqWP(&?{XJB#OFnYSQ0+PpO_Y;-
RiHm>?H$buSaIYRpozdz!tufl0kk~8tF&@hcOCeLWV&O;siM;Ou<{~5{*=1=?fp28H4!5VOq5!;#_BEOnazj9Byq98)rPjgdD21%
}i`gsop{b6KbOm(Bn?6^HFlPz~7Y<M-dcFJPw-YARAgr#?E5o!-
ZwqZLT)55Gep7T*_`iZe2fbZNHwX2xSf6Cc~?&ED5TXDQ3wZ?WEkTsPt_i%`i-
R@GZhgCpKgtY@wl1eS~FA((pw|3MDY=Mc~!a6G0RGDfS@QoKXuwR%pBlU*`giF5?U~S~bV8ogSK5oNG{M&$H@ERSI0W;*Wxjfp7d
@!J=zBkQxI|xI4r{_pIAw?H$H|~w*u?pa~8@Ll{Br}Ir)f;d<aEf*XmMM!;lz9?7sd@5QWp)7+F;3TA`BTt&p_-
&bX1KnsT<K3$p|Qd=taWTM>97nR&6+vXNV#tB4L+LC4j-d{pw<#h0OgD6-
}r#|{yXbHd@|N&qWhA=Cv|#Dbxs(m6kZJO%x>#2pL0r9pE|opgTAAcE*r$i-MWntMDE^U$<E1G2W(uz3^aVOAy)~7V%xo-W2-
8nq$GY;Ex)qK@Ymng-
3Sll#>^i^lC{Y~;jpfD7M_xk>qTO+JD9Z?PBP&nQ+4O0*3hku4O<^)J{v^4PHJr_n>&zx5xA1fdLbK9?7%CWZB4xjrEsq}(FA1Z$
HFr~)a+#+H$wSg0>}CmlS3@LP>Go-vXQh`f4v`JBL!EjdvExc&z5W1284L^K8&@$%`{D0;M_(`e7MtK<>Ym=+7?dvg1I?lIN;bKk
s#%bXZO@0psxA6Q2Vj0`~?Ye#s-5kF0)ymVcfl-sa@Wpz~93P<k6F~_vvpb5sG4p9EDOVGnM{T-
sAvr)E81|PX2IKxmw`3EH!uTejn>usA1#Z@4>r_hS@0(?se<xIsLG}%BRCNXSm0O>fQG~3b?o=3&RqG8Kd{|DZhv9Q<eQ!j}q`Vo
Ol0*PP?iQ>Am@6pPE3-#7nC%wA(wO+yn5mQjUJ87lxg?9dOosksm3AYMb-
;q$(2%2XE^DexEI7%cI&^*3~gKK9kZs?Z5)dNtdTLfSM?^h+}5*fr>+Y<`7-uuUMvQ*g!itN(3kc9;-sZ0{K6l7H9jTM0-
NKMvY=}{#)#+_a{?{PH|1!4=k^ugJKWj!yG436)EeVbrtNAK>>QWs}6v#*jSLYW8nl<6wuUGb(aYvgl3b($=vUU<PfoTQ68l6GUD
NtJcdLWmlIw9I?j#{39Z(q0IeQIx?8bVY%S!pmX)D)4DtPMEB2tTXyV|5CpQZJM?A})w+W8<svMfe0?A)%GDF&6{*4QH<eGLrG|5
$>LxoqH+Ac3N;YRYIOo*;*$PWW{npB$g1kTo`G?m@9d%uv(ckGCouNZay($>7}GGieE+(F^vh9?drVlE?(2&NU_cg^^Drl}poT4(
<I&JQ}r4C7ih=jFX~!hOer{L|IQbzpqsqByh}_U6*1;`P@8rMRp%X(bok4kdsR{%JL@;?MwnxLb_Jn>)qPb~A6t?bJ%lh)u#zO@-
0%LA`dgPbJQUOV}+RV$b!mceUD&IFQ;`QTIAS`c-OaZ?gbKwNG6Pw@MJgz?-
eZWEqq$R`k5k7Di%MXMC)=Ih#GOBF{6_H|O%m39TvEx(|(obtA7(s3>h|4IW>A?V%oseBctB8!7%aj$~BJcJJEn)Z>)&+VbQ&`+K
>YjsRd{sJ^_I{*ALokz_s9K)r{zA4$+E_RvELW+6Scg>da8I(m{jy6Wm8uM*&AmN=+7$+e$vE7>TFgpf4Cbm$p=|5nmhG~cQ6kT>
DubjguXLxVvZrH)>;8@x`tmIb|k16#iRKeg-npBqu9L%#&|N#cWmWE$sn0xjI%iE1Rd2LR7XT@6fB7?J-
nwRTN3!wEjeFBiZKjz7QY#Hcw3ERwhEdTx~-
h7eC^Yn_0&G?567B?Y18h?w#hPzAZ5_Y$TDM+FkENBe@otWLZ`+!g9Y7U6qE783gi^_NvaKvxSzm%P!C3+9i#?TK1NM&|oCJpSvE
asxAVkDV_%-
T;o1Pj5`=h(Q5Ova8sSQV>^DA9hTsLwJ}!t#6$rVSVfA?CrA1y(Rk}CK5QUOJ1=UquGoYR}hKwqcscKRZ~c(3!1DmdflQ7tRid>d
Vb91L)8LG+Bp3$<inQq=i*S$9uU-
^i6cS>W(7iLdM04m!dy1K1g`Yo;u~MKing{v@k_gY`4o8wufN{}vx?S~8Kjhie&09kEr6n*^*LSta?C)H(eL3O_n}m1cJh`%y48l
xI1?FI67+d#cN@`g=DQMAmCLy(YlM8DOBd@&N2Fj=rJ$My4ePVT<Zn^J`0W3FXCl?qds`FPdfTdI0%+)UHljlj%&VG%gpR;mP&(C
VzcO^Lg>ii)&7`p<n8Pt+Y(g`Qr^zxgXA;(80}+q>-
)_%M2ITYT89lj{vPV=zD|Po~DxjpO(I38PdX8>xOKYV`QZnuL<L6e}Mm<%D9On#H{Y3x}T%S;*Dh~fG{jxM#sA%pFkDw5{75;TpF
MBW92C`Ri{94VX*@htvr2g^iopHoEbvf55z}vgD&+4u-ohM>ZH*REOl+O6SSk0|GNwh;-
^=oq%SF{L1!`$KiZWMSuu7fk2vbOi$#d#Gg*D0is)Xo_25wgdteKlF6<9jKX{AJ5adS$f0%Fxh%K^jHr{R-
Grt2<h2zm@CMQN5uK7GKNvO(=rE1g<it)+ce0ue@S4L(d$zpzMi3<~7&}U$-
Q(5QJj!I36e>ptPX?MC1;Rv8nBF@dX%9dW1xyEK^2LM^-dCQn%M&kxiK#KG;{_Sq#HpQ(+H7y^huv6--
!nL4r~1%q670vH#xE8H=QZYzUyjryCe0t@+snE_J*&@W_Obd)UpcP;3w+XEyn`Ma~r8mAo(PvhIM2rv7yeU8!;pQ!!Xmi*Usin;W
PZm&M>XI4CE3P5pXvZIo0@P{RVG_M=Vh1E5xBCcZ5*MTEohj5R2EsVf6NZ&;B52=r0b#P%&^YbH1H79ab`+NR9NtOM7_eiSzKKiP
&=<CBHN_fzr*PjYd2qH;a@E&p8$OhtuBL5l%`^87>(>cV51NLxtnr$8N5Qf?*zesMbviC4749k^VsN}Ydu?-
SHMs&7lQv(Y(hlle<Z{3D?$ITCv4&bQ^!R^@#R%(4e@*o8O-`4*+dqcACu&LXJ^P#y<dRYad&RrLc-OT5`S;EF761y-
xzBH>Y2UFK;d$Y{<U;6})Fa`AaybvXd>LpPf_=ALxo2{S36Az*k!CBVE){Uv6!Eks!iEw$Y0g&GU<1?g-
6k=qF+I5%+~p?c`@030<HVFO1XBa;H@HfbNAstB~3B3ULUTMxSe9h%z3vpeZTYn<EVse$I87I3bB^g~@~9>3?)s^YtdTa<=HNm=r
(^j#$~c7CM17Vq1=GKO5E+G_kYljDaWBgmgdFc)c<9Oa5w_*S^nlWjNqdKuX4=W?z_nu^oD)!4GzRQ>0M9c!5KDuee1&#{G6ljP7
sjWnlB><Y`o<srB{0<;3)qo7A#Q*uyH(qwonjARS77uJQQxLr5+Z~CyHt;)>BFz;)<kCnAEZIEuY7b_|Jq0V^Xdzp`WL}r${Imu=
ll1wJKO+QuprgLM(6DDI$G;F!VA#in#kR_*`7Me9-={pX*x|j#Jz+FQ_+-
*RR55L+O$yIc{**uIx_7r^7FWfO#o1Jz7Z7zs}_Iy_oZ50E^oQ2K{pLfacZ%y45FaT?AsAuY;0RC@a6;b-
HWG8tiGqN|L(FcXD&1TPwzyXI!nVbvI32`QHQ(42)uK55OsQY1AB2<m4pIzw7apMz72Wuj$GO9v+zIRKX0xG@K2-x-
4jdG#qJ?vnp6KlyH$kRYg$j?>MVCFe?e(p1*8i4O`ia85y7E|<FEh)C?^ckM{gBt9zLXKU2ug|!D)rcX(sYZKkPB4V^1weoG(8Tm
Hy-pFerDjM((x{4WmTFjs0)<ctdW)4j#EBC&RJ7OkcGS(>=Nvr^i*P8QV5Jw5R4tZT1koG!UZ3D_e6&Vp;Ri9hEqft=pP2NNoR>d
b%Ih4Psr4T|nbRMRtw3w*D~40Gk2Fz`_mznqzw9y$(ms|=45^xoyfVkgJ$Y!qyYGEX;_^dDf=YH^kh!km9~b&EPFJ;`B&iAIJjYY
jrVVl|cL_U{PT6xiWGT0ojT{BRW3Vc2OYq)x9LKN-
71d#cLs96Fpg2;K=8Ilr<*4`kUijUav<K^q_cyWwWn<TLL<&T&3WiPH{p;|$leoy8yzn%EA4#hlWGoH15w|2)GKXs~?$a)jz7DHs
xDGKFhGHN%xo1vxh^cUGzXqTgpd8$b=$P>QH}AGrBJH)-!JmxS8}`;g#4BT$(jXI9=M%$-
B91X&iENKWPX<j{a0cw0V>E;Dk|uJ;KfhiWW&S>j#&&Hg9m{Wrk2nW%&yQiuYV_7`QR-
Pl*@+dKIjDyiFrTU}WR@*7`~F;{;<QxK-RhgxH9#f%)i$~g*RGL!Vq#fN_>tf=5#5Q!NS<aU_%}T0|LBf70z?+s{||<}3n-
T9OLffS=HJWl_HjVIPe-5DTD^>?LqMjSeHKcKZ2E*B2heok-N_LfG=nTaZahta{=?oHm=X!N{i0Xo7l%f5)qBFcYfQ+=1WqH!AF%
#!9dF8TM73<pV@Vm(5KCdr+gBh(^gGkk%I(N;Zj?`b6}lCWmoMd{>zK`sqtZ#E!=NEO;Dz;q&Q{L@Aahz=QajXg8PmgBl}8ud8DD
QBR8q$V-0k^B|4NlxG>yd|`eZp%rpb<$6HR^7TE+xjkVV#Z;!fp4j8MLLe)|J!;<k6)&K!+@lx|~%T`R@f2A+0|rAMMRedm(-
+)ipZd!=b;7#!(f?7v(m{<B?trjundPe^)BdDStc&;rfPkj4GhV4c9an?Z+S0E4q<a_m>_Kt5R)uU7$)8Kpl3|9l^fXXyoc!hJVI
WF25)C}Ec}&C;1#r><m?SuGw+nbYT4ah^W&`~S*h0nmS|Ub_qvA7M;KhZz0T|LvoqNr|PSyoOchHFJn2^&DNz5j2B2!)G6a`UDbf
o&1gv$r--hT?bdDBku7>(S?pyv1lCCBJCA)imO4i*G~#ICZso4+bLc3axeKCu?MA5!AUBCnhlRY4V)ri|4RIaMMl6U&WGNh>?bu_
-}A1#HF_jnVyebS8`5vPd?gFZ*P%3ETPDfELzn{+>}Rw}<s@m;gtwUA^(E5*{k&MRCk)!_Xmf-Dq^;9X<cK{E|A_Bt5g0aaRcz1W
aduQq5?2|18KFm!w;?_j;XAS0CBwx~rk3K)3yZNvzUUy&rsecLeoEzh_7t!ab40iI0>NOhxbgUiL3q~^_t&$=xioT;O@V&Y>;Ax=
UdSl=#{Bt6Q2i>=jDw8(Q$JE0HocwJ2U#{q`v{D|s{5i7Rt7SDQiG?$JQ1^faAwvm>UR}g0AyOu;rTe*(5vo>sjCf_1#X4|^5boJ
<wJwUJdo*>MOYMDd2PLm{H%AA^{5j7T<BB0gzjuS28D5Xo$YCXil@QnhY0wx7)IBWnj;>n95cu(V%D>>oSGUs>vWaRHkKGJqVCW#
JliijCG=u1Fgk1L_|L76_V6>NK&pk>&tfd5d244Ur&{lu5LrJZggz6BC}JGuLen5{vu7mY_i%&`%@8A}_*X@?-Wg7-
?ox6U6mRmSFoEJvieEW=J{w@Go&Vf}btAo@2{Qcoe*}B2a<@!RpRAwIG*AE)ghW`;SXfy#5?YMbJb{Wr##HlA^eT`_MtyM!es~A?
+wPOX&P9+S0mQiB?14ER+iIxV&A&)JcN(3+l?}5^veLbH=&Ar18^NXH%szBVv>4!$reVwFW30X5sjuA0QL2C577T*w*?)lW4z8)1
?^?W<f#y(Wjs2K9p&avLk~BZgy4ExT+{QlLMCqLS(kranbc`V!3Jp>`@JSBu(hqXkC;&7y2kUA2PnCM`I&zZY2}1WkUqno*-
h@?O;2wU!th~a1AB()>UD^g2Q$@(Qeq9!5URf75K9PlRY!U?)1GJ&q7V=@G_8;g+_rX3I)aNc?R$EZ)?g1d{C*cpq_*=WpLM(`Wa
hXbcPyCNWqiq^xZ=l5Nl>U|36?wceu?=*n=m_(bqxh?Zl!+5%q(Q)}h5W78q2Iqb<?=QoPnRMwe}$yFgX(6?&k)PCTakyAN0p*qE
0F8>1W~~VqLxXLiEHjg>>6ZsU`zc+z_pIO4-
~%Ama&+In@}C&E6>;9wVNfTC?j5VZrWbmk$C|bX&nU@VFUZ4YsT~;r@mpw^Q^rS5Y6*OjoK!X(fN{6G8a}r{Am~_%C8oPRF1xGzI
6-~>q{PDLU{V8d>G`Cu4LVRqj$`?#n{2GjJw)}llii2&-
$vtZbzb^tZ};Ay8)u9VB5<$l01V`x<L~yZY~*5<y!=2i0~6Oj(0Mb9=7USLtTeYl8*ZQZpzhez0|TU>=B3?GRe(em|7%>a5d<}Qz
ZPYCca+&u@duoSJ}aB4yE?TiW;zMtVH^>5|jes`c_COv=?#TK_#a>@ql10nW3624HdLGxjUH-DSXtDUIX|LnV&O&cG4cJ4cqZVc2
W?04w7uFjaO|~MZSL~MJ3k5GS_o`tN4kCZNfUJpU0!~aek_VPhBCLhqsS5#>V%$E8x7i>?ckAO7&r{$16%mJBn&C+1ou}zB0I0gH
HJSg5`RleT$K+QtHW~O*sIol@eg1<dC5B!;yx){+~CQcKG*us1^W?R#jl-
Z~}dS+oVWp2+gbRE!za1hFaY2lLYGx4r>|j*64n(9d;xFx|X0hTA7DV9PIidYCB_sSV}gzgN_d~W>0#TYSt<^y_~)*T=M#3RStZC
mF5;&a8f?6YWn{xU1&nu;LJtGPvI0^H;lLzLV*Xes|1>DXi7rll3oAXd~4jmn{&^Unh|uGEs!9-
p@tvh4{$E&{+4&*ePL5@|4CyFv2V+T%3fU}v;X#9tn^5phLuE~*n32Sv7uSBVPT_wyqp~^id39v_hC)De%#N;3L}6Xpt$H549h9%
=zNOrQ!cliU8iy8IKo=gY3*`si$_+3z?9zUQ*T|>k-
sRCH^CkBCx@j<06#3@QV^Mjd~zmYZ`Amy1cH?ULhRuICC;;vUQ3+4$O3CbwncBa6?-e0h}*3JFLH2IsJ>AX-
05>$aEP;#c5UNG$RN<%7nF*GwSAbIlf2$2|Iy)S`V+zac-lM4(vIv!q)5wK^QB%tWA4gNY&(%koVhnx)1Gpv_Qaf|tQ;h<4P@{Aw
;vrfv_9egvC4-YfZ0;X_?G4{iu0(+dzXVkSr2z<eN7zNz@jrL0VFFKYKx4oGKrQUArF90b-
8+uGJ6kO!czNn@jiRfzaj&{Acq>+P~b=cqrTpRgC+Oa^&tUh2aavl`fzDne)!V2r<^~%HW}D8>_zjK4`&gB6%kj5qM)!gvsN{>ru
|#u9+05twa#gw=Q9=svlTpq_UjGeQ?kZFi&kMZzKr03a2E4h@OvUft%*Br6`pz_ajN}yRjaZqNt44dVdso*!-
Cg~^J}53L?w+IwvftezW(K6ggy*}o^zRczET$B%22l`j|*%9)~Nh?1v#;vOIZ1C=2Rro;r?A^Q<J=41lzZKZ<8r01IKniVC0$&S2
sZvg|a--X&~KecEvT$Y$q{+Y)3kl^Z3$GN1JgHd@)OiOtMSOIs_?*^f-0O{?wJBPLW?gz1q(E81=fS23Z|#dGmP^xsYE15qYY-Nb
WFA83oV_ZAfSf|EtFxPmyVQqO}O2cJkG?<Cbm>KTH@V%Bthzqszw&nZmoRi$M0SiZ?&dJ_y;lQ&QWtqxEdVA|{Dy?Bd_JZ2Z)0;s
vx7(*XL;R?huy-0m>s_6-
u(7?ibK0_En((3nyxZ1Lqcd{><Ed;7Ny>2n?adY>6^Uz`z|{3=V6lFMx+Wn2$;R#W_^3iq_X))j)I!6*@i)kpssn^-
rA6mqz_cAV!GE^vz{5aE<Wt8Zu;6@SlC6Yz_y!m@%f@4ey|p3`vMN;~jIlsoLITR2d>MqxQ(90J!257EwM#(c``r8-
b;c2GbWBv}iuGyju`?P}16X53+(hpMU(Q-
svC!~WI7S77^Kr1@CanQ4x!g*ZIE^lNoGqwV=H7U8MG{w7yBwJi*T@rM5SJ6x{^y$Myaqjznp1p5NFE<KocBlrd15(++porBo6%8
bwq7R}<z{z$dhO_<7{Ghh=AOAYVF`}bR(b$xg5@l3rdR8ETjJd!n=;>0B#D=NU!yZwFJq<^artbk)F%%|EE#YU0qlbIz#ByrSl?-
pdfPW$TgC0;f@J$jEB`B;C`H9{hJrA|78f&w_u_hXMMfAiRnUKtsbBRM^4lgvUr_S7Q6k)$^GqJ27P6Cf?dO^hkb84@7)AZ@Vs=|
j()BJ8Uj|2au>jM7@Do`m7`0On+c7FmQQ!BzMFXuzL+d@Ff$yr<S`&4Mn<Im%f;@iBOgX=oir&)!CPno@e?wb>?VIYa+ep##M342
**XW1<mxNx2J0E(z)#o1*=D6_jlLBJ^(n{-
Hk_6AD?J521|VO;rb?8?o2OD~dj`a_wckzsfCa6Kb;Cvj^Dj5k`pAVt@%K!bRP*JLcfN&?_6Z7PH=O>~5pdu}vekB@HoZNo2$uhe
F|voNa}?$mJH&w>8;=)5J4Jj}7|ER+t2$YCynr8q)5&nit&hLa}Xw9^YABF^M@32stotqi9$3G>HiHZ@@3|&bndSGeGHw&@<BPu&
Wyi#dMFaB_jrGb_ZSJ;_?Pvg{eoa!E%9`^~2n(S@s-
Re@xCkmIEUx3(KT{_;F;v40tG~SALjUZW+8LJK*h?gFkD}k)T}qGbe9O#K>Z!^}#Vr_FQT1)TUEeaPsjYT4dN*Hg!x|6b_KzkVk&
sjwK*z1pS<}oY7l(ly@lT{O%yiNnbu5nfl8)(VGJm!wmerCN!r^?dcEL<cJVVdOAZq6W}@P6e_x#S^!Pg+LJ$QUTm`!)cqA;jQb=
o!wzr**|mEvwct)|_;z52BOVed19KW{i5D~0Gd4GK+twc+tWrIO|3D)>c2Zyco8}-
UdU6G?v4q24>i<T8olfdZv4=*oa%tQh7_Fp}<=pVZ*uU{}IPZ|Pf)ztPxXM9NA6BB@!d+Ci@F{X04S`gysnJf-jnSsz@`-
PxX$j?xY%&9pI0n&Lw%f8j_y5{xFf?s5pyysYyAcp%VgBG?{B&{{)I9B>BNn8E;L<OGK=;S)WXpt+(#FOfB#R#+4r(0xea{Icf-
9KY&&XJOF0wL1e^Ba8?IX+Q_qI+mD7KJ~9ahC(4cXBiOv?!=@XWI%>nT*{fA;APq9plUw1~jW>9bTL$0EYz4uZuOLba%IPGwvjbf
IzVbHzrlc;+nZC@tPpJL;q~j>-
HzR8nBxl;T$LD*>+}Faqp3M|K6T?$n<deT@f{%ZE({GcZ~Zk7W)HLWeC)+}hAgFh`byV|i*2OZ(s|pw+^14xD>k*bl!~jmbZ<EOH
L4tRt;Vi&oBVTakTNi@EXncsO*DN#@;!1L!dH0m&6Ks0_xYNwNT0x=FE4{pTy{!0Th_?8E=E*cWAcF!l^jW4Tj+y4)U-
eCCy$QQx&nJ5zHWmS0=nIyS|M%z9Ef0x#%s4YXsyZZoG6+wJ8FUgY1Ve@^Qo-
X#1qervPc=#Mv_!L)#I=<LVjz6{y5a!kNYZUOo1CdLXF86?B5YE?iL<W4tx2NBuX15ux~;mTUDl*mjAqF5mpMaWel)R*()$x#~*+
?%j;H<8Pd@)WML;d>a9D!xlGvcn&JEzCSIbA&s)?*RrNGd7rT@*)zXR|fOv*(oi-uQKXcs?95Rs5+W6ee329Z6zjP(vZ8J;~EEYw
MnoSb%t~d*|V;&FOxc(yhB8D-
(^t{tq~DOCc<<oTILC~MzKkz*hWIzS)%`GF9@}7Vz+Mp>;|$DR;i#=RgAK)107<8rs|df2}59|0hVa+<ltS?U8BB)*xND~XtPX`w
e<{F>}u32Kl#{6W$XZkF^4WtSF%BAiqxp}ylJ}zpB#tmUMr*i{3p3*!GSq%SJ?6J-dWM8Xj?{-
=i_;4&T(j{fgycizV?3uU%(lPD#VqfV{dqC8jA$;Q#~P#0Qpq3jNiB5D@Sy27z3AGL^ikima=*~<E<^~0LPfU8L{v&x{g;j5%lg*
e>1Q~a*6t#E`emnSp8$nckUQvc1k2hXe2r!LMjVN);g!bb2s8ibY6itbOqZeTMRW)-
3nd4x9!zsun~(eK5&3W1ammIO~b9K5nXyD4;uyN(PQI%+9iS_|Nf5YA-OwiBXP3+H)gf9Lt9MleP{*X8?DduH*0{uT{}N98&!eZ-
qEPyuY@d&sd#9YQm}&x&G9lg$;OqVV`)gcISJ0Aw*71V|3mI>7Udjz(_Jl~1**wlx`n>fpQW!UJTP(@Q^HrAY^n&z^aB2EEW24U+
Ymk}Bu*7OP_F_DUfq^&?D{x^=+i*EX#M;+96r5|z@!dA#MhWs(5W^fx*EgxBlpke^WLsVc+jSPvM@i8+hB)G>~_Pu+dhF4&Sb_4w
EF~y!m1!^C8X)}jBAY7n3e#X_Z$IBnbU39GtIg~FY}uWQ4&9IE07I>C9d0fXK-
(z?Zvd(fjOr5`IMYKWy>dmyAZ8Z2V1y*n`%XIdI$4m&OSbwqO<-=`BazHcUSEdN81TFjbD10gEY<HU2N}?R@dV_h>-
aHU$Xb#ezkw1ER8z`#j)X=?`4Uc?L`PiUqg?4C~TiVF|2fjmuxL@Q0#g<AEhtQzJ5AS{ZD?ojXVXd{?(d@HTcrdIu}1)mf>zy$H#
Siq5~qX5OuMpW7oBZO<@j%naBrJ79;Tba!&wy1K$0g-
1kQOsoIK`CPgfFk+8eAZO09s<3k<ZjdeT3fKM&a0j1)deOaF8+WO2P0G0YgM6Ht0_$Jde%9jmbq+M&%!MoC+-
OM~uKRi_Hf)P_^%44tBU16WC4@YPwzQ4_3&l6H==pc}me63u<q+OtfKQfO5p8TeO79&ptdJ@;6VOlO}YY>-
|H>GWw=XvRX_DG2#v&(5j=><uGpDMaLdp!|@#mbe2qs&`+Ol%{^%q)9<-
+GQSeYmK0bBnhm)VhWiG#Wh{z1PlFd1!F}Wo}R8?wP_ak{aZlY;(<-
cAIWF3cG|TV>ZRb$F$^z2^Tdeb&>gXUzfn#F{a@p8ruFjE6GIQaNmajYPA&eAL8_+`$N&u8M=N<mx;ejKUs_I<J~Lluu3V<jc@w)
Zg<lbfDRc&dUjG~T017b#}vvx8O-
R2=y=ixem2P3hbooGCoaZ%@(XX)v9KMO@&<lgnw4ww5KBR(A(C^;H_Ce49X3r0KHjqu_yt<EK+}0EF2l^8%IsB>WBuOrf^6PQ^!v
<ZlKyZaOKVlRl?o<S?g#~b0)G*7;6m&Lwjd%YftntpZzLSF<7Ts|a|4w&bBXvvFIy<<&^VTXAjZzBnCs@qCU4#Dp!MGDY06?^uHs
^8647H8KyEZw%5%Yb(#014s<c9w(<j4~vfs0ea!=svREwBPThlQz*gk1r6>KkB$yBt?vKQGN79b^y{!c4;!U|ylun)$A#vfS8%m(
DdTCzq44vc8t$=|RGak4K49KFEo_HPGK+%aS%I^Y4lx=c3G@yekzCl&ybclauxPG%TR%Jr`Kt-
^}~RJ?3ecwOkcsnd)u1Rw0qwmn4bLwT>?v?yq%vA{6%*SQ1yM}u+QbC!*E5Mh@*(}PD;6W^M}&s1e%Bi1}IAA_sg_TJzw)SfB+>^
ffA#N1EFFCG>(Y%XENUHylVlwJSw>LGFzADF2BWPJC%NJ8v81=sH@I|+uaO6fqaL{2P~e;C}UOo_93kG><T5l&(K(sT|naNkp7gq
2UVfBHDuI3r6KuGRBl<&TR(_eZc3=RKOiFi*~?^P_||m81O`R&CnLoJ}=sfuHh>w#QK>rNk`ayOTFUI*g^x!`)FEfh6BP?Yhk;xF
>S=xrgxU$Xg$FY>vO0nlGH$n?(YIpaGnNcTYXs!wx3mXC@<X;GHzux5*U@w}D6h!_#4(Ye@>rkMi)=4c=M*(~chyKPMBA!l71mQg
;q)g%@ZHCS9TSgOu%RTb{KkzKkn5Jp}<78`|$x)oLeEZ%SesFk=KEK7<Nii^90g9W~T{_=HScjnJ~~oKzJ62;;t|eONu?2?SH>5V
}UuOX2iDD=(>yuY&2Nt1JK`$JZ=0<F57jKmXYvo_qR!U9cU=x4#Xws{c;I5=Z*lY~8ud8C@|eEye$k!n#x4Mz!^X(WaHEw3)mjri
6p{YXR~GjIfg7YA|ndJTG(wj13Sx*(wmK$$xvt0X-KhB|4+|z$7jXIv8GJ89E8>RHu>-
#R|(_%glqBKGzwVoVP2|8`#^Ej`Nl26{|A%5+xK?T#9kTl*FLI%KowR4n!H4Fh4z+IbL;)fL{kT+U{TGTgL#+pm|?5;Yb^5tavR-
%)8>FM)B8Ag)I417nCuY45fnKHN}5FjTKt|`a~!6RziE1)`5vxc0P;Im>lmoEl0UG>7k+(?@EO9M;0!5I-
&VAzq~+H1_0iR{Eke1`jl+g%V{F>T_Um1B^LL7$i$J6Q*&wQxG0ML`v4j!;2y-
X@*<UnLGyN#AV7{tO84hQhxfp0l}?az)U+aA>ZRjiG3>+S^>)W=_M|~PdE?4S&PA94gy9K`JdAZ?4*ul7s&FHCqlS!wa}MQ+(~Z5
h=|*6Ns*HU80Dbkq&R?KAp*<C{!tA%<@rN!TN^*RjCo|_zYSob~%DCryt0`*vsu>u`IOFJ}{^BllYT>O;+YJKstO?q!2aD<BN7)~
B@UAG<kK@O6PVD6~cm5I&(!t%4qt&R(MBI<O=#Zyy<G(57MS<QLXh2x-5Rm468dF_1sYSu-
J)!f;w{MP`jPQNspU%BciBqWbNAlER|6ohteI?@oyxBQw>9Y9I1tS~@L}oAx?531YBlyG<itV;M&vUv3{BFP)j?`t#Z*2+=5oG6{
Y*U@IOAE%(qStwxSE1xMgLY2%(jd3QPhS{ubyTgr@pYg5WA+rsEvUR$=IzXodqH$Vf%IVg(r8v6cV55-
@Z<_c6<mbdd<81+7xXVI^$FLnrKQhbvpg}P%I*7kIF#&tS|=N>PXr@ylg#G}syU%9chsHYNXeyu(p|m=aU}HjSHHZh$oCU}S=27;
s9W!&f3HbWc8ItGx3nzTByTCbOA~$|OUH`RB&60cFE#^V+0-
KgW;jjMDUPOubR&;~5pOTD5rF=dhtN@^L&^hI2A<3{h%9Iu;X`bL>nPv_ZP_;X6-6}$EQ!xq!bM7F4m@mOBX-
B*sMbh!`&WC^3Qv7&lL-%jumHkpyXI-
6Ta12jL<YaiaFeg+!wd|!zyX`OG!mltmON&&kf_}<O2Kg$TlC3ED>Ik|X4|P`jFNC1(>^w)N1T-
~WdV8OIwYhZMG5+`MS9ne;cQLr$>edR3`bnTEe>wA^U+7kywVT5TNe2-
SJ)y7(L*;R&vOPrHG`Rlt?PR8pEAP4r$sv@S6ehBCNnz2ssDFweH~_49ojz4H9F#h0X(*2F9V!U^L{5!($`uPx?Kz9(P@I=i`OB1
3od5vXE0OByw98vsS%<c7o8D|_A|Qf#xtj=)$Ai-qv8VCo#{n$*Y@e_`)k&|t(e-
<gpmUCmM3Bd$~;*Obl#Z5!w<eZDfDUhd3O_?RpOUQZXL}KwLIU;V^|SWw<1o3XzIU`aza<hU6`i1_qL{Q`dIJ<<Y%AIY&?Q@13G=
P6#jo^YM$=mNM$0EtsmR}o#9I=D@kinWV&5gLp^PnPBxqTzOot3S(T`bcfmkk)aw1&M1IYm#dZ*?1F}X-l!og3>-
BSZ_D0zi54oIQFQL<7Z`jZU^xQLgw!}M*3_qX;t9*^KN>?Yb3K@^+Gl45O@(NL#nI>!f5%1NI*O-
ahc=yXMha98Ax7s#wJlp@C9<%D+Yw?Q6{XE-`R~&?j3M;tJOYjeOt3daj6`}}8kWP6_nFk{_U4i$O^v&}mY6#4_rhQ<u#-
0L`l{O6+#h;-6<Q*D+bCkGU{jBCY4WI*6{gcB=iTE#kRD_Mx3QB`v*Sg>es*B>jL}n4969W2VJY@MrjmRDsIOu5iqE>`QMBf-
$Y4-zsJGl%?g4eXn-F}H-
Ffdi!*O`HAFo$e;tJ%=OJ!!;X6558tGVQ1Gcvi_h^yKy}ry}d6SCfapuRAKkT@Ezq1fh2X^RoF2&)(ZDd;HYe1<17Lak5f&+tC^u
;ep`}$8+o!Sa9yNn2?<*L*ue+?SPfJ7tY7=TwCX&6fnX6A1dvv?kq`+W^vLm@x{XK9xJeBiEiLv^NYJ<^1necRzwKYmOyys(=Y>o
JT%=8dmU!~biOthYc<8;pouu!o`BF8oxHC*N|Kan|JLvcYbv4((Kb1>!tedw{V$iUMObqOh9~@Hj+T|h6MQ;@?z>TomeZsXFY*S1
5sMRNhXvh4FumU-
{sDW5M%;fj_5<&N4C;c6%*O4_DcqkbiR{F{gKe=1<hjnzF~5pjp4N0GXlZxBGy7L*vQ3w?816cHYa}A5{^y@nU?9}?$HySwd%2b_
ziBWV#6M4KjHIAR9LQ6T0VEa@3THJQsYDTpE<v}$5|{$uioXqK5m~qleO81n=<f6!&vCDjBmGjo3q=jR9!0H~stQ=A*C3nK7p>x3
;*usx8cjbw-XoW5(3mI9Wt@0wX8#k3u7kT)Gmc&UHhcBUHnfn5^fii)KdUOBy#&*A1DPqZHfav0Gz0*HtMx0=m=%KOKZnZ0#{Dw3
g4V&F9+)y1zpA5-XLOvvisc02bh%!cfZXuuW6s4p5zaGa^X4<7%(a0!0;IxuFke1CffwUV@V|D!QB2nN`$c6cYRCGY#!0`H-
UU?EY#N0<gkAY)P>@)y3xrv7K5L?85nnq7L}6#hN0P~#;|k46#P~c*H_|FxKXJEEq;Dl>Z20ab?b<L4hrY}<MWD;yeWUks$kwdRL
6)jhENo?gw_+FW3oj6{qReiv>vZ91zDmT%CVl^#X$*(Og7=^r9VTZ4I*q*1yXA6xe1-
&fJxj#umQWf#)%Wrmj7Nj<P<95|U5nGNMdTW8jO#gq{6Z(1ZdI7#F~v-
OSm9Na`V0)qH~4Kbf*lkDlDpK4Z|Tg)&3RgsB$!55lTOu0b!!ZS#Y_&<jZq~$Y3dOZ_lYWuamiuQrJ5eP&pOY&+0Wn1SCe&958og
7evsrb<H(N(8wb79)!}u_TOdYk*3YzHQ&#}Ov(Q#VvuZvypQ||&$@wDF)I9_<j@5;HIDA=Q3=^HM96HjcGj&1#$s`giad_{E)@XA
M<P^!oj71KNF46y3vl*eGgY{Gpn)yp8tTetHVyk}QIpWq()n%TK4R%l+J}Y-
F&;&Y^MEOD%tAg3uANzKbQVG$=XRJ@tJwKKXrKqtJc>Q0AXNxGSSMdIdl$5Qd+XB0Y1silIRx97?^s;|C{96hhmC6TR@})Nw?IuZ
JL{$FT3f2^#VPGp7F1UzK=<V*F?+iLsKnfYMjiMn<UdQi7-
9um=wlY|?2)cw3X(p0F*#4E;%iOV|wo9+jbZpJ+OX`lDo$H4%XRNdDQK$k>jlSbh)%k>7=Bn5*7Cd#9XiS)7GFE|!prXf!B!&kdF
PTQ}xIu<bv5__`j?~F|PVJmoscE%u9G&^TUn`o!UUc#A*erY$1d!?p(q=wg`%Z#YtxPblvbNJojjj*DOHQtZwnN};!%8v*!V*e8v
2tW6U9YJHU9MV6XaUENnNmVJj?USG`hQgGh`oVfa1~eiGi;Lfv8EOjxMYr9FtP4rEK7=?*lKQNBwNM!R4aMCPL_;%uhApsyn3X7;
Ihw}$8Pqtr&3c<2hycReWQ0guEQ9^{QzGwFZUe(vTJ}xSE_L<(?_3;xovAl+wz;^an?jM1dXO0=z4XYg~^<RglYfOv18nrS(J2X$
7)0XPL%@_CvlqRk5m`C`YV10@>Vbg0Nx5C0!S}AW^j8}LdP3%S9g*BIW-zdEDdVFs>mS0gU-`G9rE`oyHC7%c5Uz#U-
6}MTZqCySdzO46jfTXe&8!c>AJjU&bVL4bv~=Jbcj3Jq8qa4h1oNrVs6^Bsb9lAqyWJ;TXjaMO*e@_BY<q%2>|v8)PfV-RRW{hPJ
KK-(bpx1n=_&rr`xFT1Hx7H^bHPBm${R#D{_oDPqJpMRRL)kLrRFfkBv4&-U8pJ+W90$#EjsUR6LZ02ySPvqJ=<wXY+A<+-
ZgWB<G?1<q=;`NT?bP&x!*sDL?uA1AYrMn?Yuj;AeG)o<<OGB?$3xz?de-lNCmz&a0zaXmH$}@vCE=n~;vu02G6-
fy9%?)tDpwYh{H>7)*{${ll1CBG{KJ=b?VSBkJI;DHagMh0J8}%5Us|!NDC+0r!5Pag9^1*K=4UU7A?O#^3<81Re3sGL)sW#!*N$
ylXjcqF_w%^JF-_PaQUSosm`23((Ouj!Y7FVIEjiS}5ginGeoYQ{%G6alLs9D=1v}iyrK-
@mOarM5R`bTn!6(BUYK`3;|~8Jj=1CZ5~L#6mYBt%C`@hJfaj0R<S~SamIRq-15z&juBO>ZQ9H{ZsasmTuW@7W1$s9-
X?h%Xu^fh#1<D{&2O_8izQ7nURbVIu@m*BD||>=6@WcFfQLmNfGOol(&R+;SWx0d_3}_hF84e4gIG>d9AlD=;#(J?>UpvhjtAUXs
4=mOmn*1;x^J<06PpSCvM`~sLf5(S<RY2C*5hI_jY(-
s7FUtU54W7{wc;_;HuA;>CcG+L)9URDRe{;B<&5=0C(#*jh82oivfY!@cQLxrIm(A6m3C0HJv4)MIL+j&{qHt=(?aq7Um)P;mTEx
pgk3~>+<e|rUvAq`)w#{|lk0;j5EZ@y$*{UZk<IQuKf9UA<Wv6P68{zW{ZYMY$1O5xM5H>Ho!*5WRoYw4ZH#=-
or7egUJgG<Fc4>3a)bnSL85G4P92OA44jpT`6oJ=-xoN-
)q~Q>)M(RgD~3bmodxxTxamWcBPL|G5V)~G0OumtKyx2EY^2!$c#L)8tc_>4O`$x4qowQOq_}U&05L{O)pL&YNr~N`X=e~|Kr_O3
S;!)`@Wwfj$d-
Cn+^b1vc!7fSz{+>hr<({cC*QHaJ^@_gets&x(uhPZFnDEJXg~p_`0|wXw)dpNz>{@ej~k(Xz6;smk+4|jI<Ov)ce(k+xPA83Ww8
TZ5GZ%Bq(AQvs+AQb#pp-
(R&~49TjY?(Fp4$6^?RKLDPT0rKh@0i7yYn9c9ZG7NVT=>1I1rBk$yv@E8ocR3hEV6*MM<kEmsuO+1QwLOvH79vkBU|@VSDdgdLD
HUM+H~6q&Qhtm5L-
ltoT_#D^qHiATEXyo>Ex5o;JDPD|0lz1ai8!#Osj_cW~zYjd2XG+qYf!jow1o;H=urqQ2`rl8DrhC4hYm<6C0vZ?cKY^bv{%lcIT
`9&0R%`?ipj_E&lXP9srOU-3?qgn3iq5#T2r+FgBE&|NZlXB*T8VLfDH9<5Rf~}J@yEs-
*zPsBDV4*7bK3qSKcl^x;oyWnlH_s7cMi(IE7g%R%cN|jn9k4p#krg<CJ|;hj>^x8bGX0S6HSfvky*vA)LcDy<M`xkwU1jX_CV0K
R;+w0F<+>>hUgmhl#+RPDCrSuHH9~2?bw)UzcH`Kj2Pw{w3eqHGC!JQ}EoU!ke_Y;t$pLBX9WR^>tRNo}{S(>#u#Y&hjq0c9=|Oi
fN`K!oO^Bkw9ZX9g_FASe6e%1!nVi@KrJx{QOVnu6sJ}t=3w@_AGDi(=bcK<MT4_(9<Kk?(l@y=zoC>{^9q+e!*;?-
w$Dl{N<l!NRiaF@+F9;s9Mqs$RGz>qlbm5O#>yy-
#OoN?{r&#sUlOUkfEr+i*{?p}e!~$cYVW(y<VIm9L`od~fnf9z(p(%iIh+@jdo$p1OB0>Xi;d%YMo>}wH3*nf3_8N|N16q?1n7N$
FG0d<&K4>IW^Q3|CoGCV7!Z-z-
7yIfNReFSmJuaP4W$TrF)NtteMz0@_v$Q^q97E7>0AHO>aC~vXQ3E9BZHD;3)4ip_ixGhmZV+Mp3DU+Q&P8nfA|&rv!T@jrfU=Iz
s&z$EmO;bD12Cs(9I8xKk;R7cI^djGH~jfT=q~%)zw#kP#I+MZ6<VtZn7eBkf%1ZwE6eBG*87m7t1NMT;7qa3zQy7E&Ck6u(qwMc
gZYi~_<_}m6tTcfjAkXEB5rZ*t7Sj(nmD&(Pok4+(aDIVx1Yb?x@oplZt*jXizQ;=9L~RU9ozlvJl-
r#BV!bAD`)e?5Ew~$8`{84bQ}ux*rF>qt?U)Efo>U!{^Uf7w05sn9tMcqxH5FG6)bU|0K}M+np`v(^Jy1wrQWKK@a&?V|GNt*Idw
t1QUE*3d?P5@2vu{68Kz8SOSk-clOWL!qUz7^&qa`7Re^gUUu$Alj4gUD-
lQlFgF2yOM#^`k(dG<lnoERy4l-$UReQLWvMF9z3yos>Wbp+v^szHiSid0)e8hsOL<3eHsGnYx-nZ#oOWM@ZUjy_gIYma<GSF*EC
2Ew)Me4QMU<rHl+}(+>9T6UC7!Il{kDaLWALI1}R6~CfV+*O^SLcmsYd^Z(0nUhJZ(|IM8~cJ|X!7s8D<z>L1eQ{`IQY%P0CEC1{
e1S2Yy4M~o`I1N|Kz;Uc3fPQ!=kyr@xMc~;V^GnUI6ri_>9fy^M<E^^w;~mT!cK)Kx0q}lRsiC{}{&KF{_vU9DwYx!<~R7if<_CU
22xARRE_c^qoK4LdXWlT~#gQ_-5yWyUj-7q2pi+j)4bxPwb#FU=RW5g3(s*c*o;)a0L*Jp-XAC%jOJ)QnSe*t5&l1rB&V#yFf0Bx
XrtQQPGCd+=)nk60w7{*39%dvnH1f-J(yrUEEwEONzTc7<5y2s-
B7PbVLt+MjW|#A)~k_nkbIEjm`ig!7}_p0DzAbxT_$@9iFQg^G?PzU_p(IWdVJPNW^LPs+GsoXTIYEy*_xkbR^TfGYst(V?hQ2)O
0|MnJssBEUc(x$Q%s@{3GQ+%{hRfpGFN;eMF&`0$d$=rvOTKLH3dV*N$s8=c4t*2qL&GjQKUd6T4`MC!=azpt*m8j|g0G++)6=%*
Fqa7!RIR$0FvlP6Iv#(q><PoT{S4720;lmpa1sTj}V~lH33FG@45E4m1j~jX}&Q;aJ|FnC5Lux{&?b*O3JU)q(C)*&0iY=nI*~gB
Y1imDMTh6Kj<YZ!3zrE1IKEWX^1IDhLEk?N4`<8%$&peWMES0(+6?szZjN7l?yzPyr*W^`jc_AFP2N=f$axvosb?PME9#FxbreVH
0KO&Rbn!?)!O68cLWJP`L0oPWWwfo=}YItXkp|q#c}$$0pKl^4{!wC3E8t+=lfFVwl4l7|d=~8>oUrKJEGv4Ut0a?_dyJR2c%y+i
Jh+7G|Eu(-
T3Ff6IscP$Ao~{+CGZ02pK)UP5xbg^v++@)A^1(>d7%yRiFjZjxl1eu}`Pw+M}0d3g=c7@75gE_mRYV=F_$aR5WMRQVMPZPgD@;k
jVd{6pl*2!Jw_1O-
vRj3RYd>ce^|>Oxe;_qY$=hdrpGtiK66zFvNJ5hnMi6=By4@_9rg<I8Y|3Mneh4$!M)ZlT#TXFhh2KwAzrfu)BVsl4|I@M8{!Pj-
mLG0sxW&J+CIq^hCK=qfU`jrIRUS#p8JOa}PSuTNL58lU-
~30C*n!QnK46!cGSzx7Cq1VKmOF>Bf#(DF<ku{98?dR@qV@{)8tq`yTlHs`R;yq8uzgU%x5>U#MA=+`F>)JX4&`>-
c>W3%Q|SV7bqFBvd$wkcQyomQ$vhHdyctKPyfP2*=f55s<s1C>dfc|r`<eg&<asM9?o;#Uda<{@;4{a&&SVYhq+mxg~KsgQ^LX1S
)2+6c})45H#KG7o?HNQf|Yw9Ukl2BE5M0d5!Y^?W}66ayDUJVLFNV(`|rk!BL@X>`i<`vq-woBCnGPNS@k<%H!I$HE$Ne-
%=``}Quy#4i3f|19j|y>AL$;+?yk$D>3NdK%18YrO>JQS{Rspu#TG+?*JO&PU*B?M)X3i+6sj_TO@HUokWk4r-
ftY{LNr)hV;<N_lX|rZdra$I1lYLuJ(%5;J@jN9y&}2IeCzf-
^V*z#@TTUX*$IWQ(!uEu55)O2vH6+WptWZ+SyQ7*d@8AiwB%#rT{iCy6b6VDHo^acY+C$T;%z@SMZR_2B*ckhFYlL6%})p5rh`a>
5|DGx*RMwy%%i8H52+HBYN$Cb2b$>n~M%8!3%8H<&OM>=sa+GjniCJ9ElQ42Mlk0U`Ks8E~zVqIho~h{(;=&yNVq(;1O$g|%$oBe
P&(DQ-KDe23kbk+D(AtF_h+IxlOLT$_EVFU`o`=tiiY-$CmnYwLwLz%eZbcoeZ4J1EW!D|w@sUXV?5-
PLU^uGbCf$x3mmqDh)^haThkzzABh51_JXTLd?h+=Z3X$$q59GKtk_bFJw>s0n<~TBIvf3&dc*&Gip$Bl>=A_v3hjjt|ldt^<&2b
4-yMhzeT3IxaJpWV4<CHNhNsNGw-Motf`*pZYCbKnOttKK$l5G>d0gi`Yxy*^yGRs<Fc*C)#Q<!Iz53|3W?3Ek&yS6hQXF*m9*~>
#o+x8|s$5H<S1OpW~e|3x-
He6&UMU*t)qjKrsIbwnl93xW48H+@a2796)=g<Qh$5O!86slcj^XElcciJ35HXYQuZ*rOVF`AWL^%t#ocx-
8u!zzWbW)^!iq6k96Pp_de)Tt5bwigRRcQ8F?i%;MUy^n>EW-
t$rT@H>8XqL8LLbD_<8=jCo||;qeYkdYZ%&vht<Un2($<&Gc6ow^HXN2$}O28_OctPq=ba=Z)$U<(HJHXkCCB#0-
VS2v4k5U`>t`zFRgk-Zrf9L_#~5>p?bT#05m7d@wa0Rc&alAM?K%K!Tyq{zBe+TawlIZ*))NTlrkVj8P;|KE{iHQT)+D7<d!3vup
iIEcut`u_ZjWTeiq>loJG<Vd<cBT?m0qXrk2}K+@xO>H*%)-?i+aY-8DAa<gva-Wmj&XF0<3IiUHrXp0nGiC@M*f6myuLME*9@9=
&)V^b&JsycHnke~yjJFNaYDH*UW?XmY=%kpTM9(|(cr{Q<CzV>_C0kE$A>2Hda*Je6{GO=5)VlG;WSD3O$eET!rh=J^<<*2f1@;D
hY5W5yWzx2on2e`UBGigPECr3oz?-
W<PrC<7`5EJjBPrI@B21MyD9YO{0T~Up!q>ZHr%6BkXq4jrtArGANYH$L}^9bAK&e*fUEDvWf7R)!z`KiLsZ|o}n2N75w8g&mKPB
zR+U{cnMEn$;Sa^3&}Dy9eur3<|ZL?JpL4gMudKG{Yab)z!3fl0eHz%@$aR3dpq61(5BE$%uW=m8Ut?<obUIQ`Z&5*cee(YG9%6t
DtUU<F(JdGIvG@kGex7%}VI<1`!ho{bQrqvJK6JpC>k^0q2D1v}?t!;8r6_}_0gANG8#`1(d|fmUnYj)*_S1h(w63)Z@(3<?k&#z
>#KD!=0D+%@@m?Y>42EM(iTQ}0&exmtn>OHn<@N&NpJgju9N+J2-
zri<0))p~O3E#<3{!zVMRXl0BLJ4T42Z+E)98xRJNreMnSOkhwM%>%UFQgkJ4-
7qSJGktd1TT3u>IXl+*LR354dox3^nlJFBi+^$?ea#ATq<l>{Vb|3(-
o@DLk568YxbtHrfCsxS;|UfV>H_53x}Y!j7^Zx+GKfR(#~My&OTzO@>FrWvG{`>Y4Kw$!p&Gae_oM9f^pVnJcN9t)iY@4hudftvP
9;<5B2WocbFhie#Ze`GEEi=1IL`qX@y@_1)GJ=r0S>*eVMFlT+1LSPB+nBu8xOfHwpDumlQ>n*ak!q$7ScJvq~Cb7PN;BzQE(*St
Bf!~QX=WF5RVS7^YLGOiF<`<wC156?1B@*XLF%vdi|}z6DjJo4d!-l0P`|af1%Hd-IjF$45XRn)>l94p8ZMg<OROm%)OVS4B{aW<
0Qo3aP;k}dp6gF`-+pBXvm%v+{Muhhav!h4cNiV8U{t|=>Q0=wl@S+eTyl#Hx%j|>A&!=Ji1tQIDA1WX&eKTJ|`LSp4$-
x*4t%a|Fc{`EjE3ec$9je6tBE0^>3kX5T5N?0q~dgJHZw!ymL`s;48pcm|EG}z=-&Z@$i2yg&It=R6g$-
1(P4%;YSO7qoWVJhAkvu#Bo|i9yjj|R5iYe9t6N85^+<$`~Pm-nysp&j1ZLMZE2^wil>tXmcF~w4e(M-
$l+>=L3oWv<lU{#Lr=$`nt{|0<|~&ky*u>Q@o5_O?L&>_Y1(pMq7XlTRfw^sAu5~G#<6<3Y-
$vg#9fB902*P6E}Qz;tBgx1kNqUm%Y;@?Nk6&xjNAn)_%zVTPNpxmaf5b!rw+Lnn}k0-kwKViD|5e9CS_d#@1^=<*4{q_12R-
cs&`Qr$gbv6Bj2#mvHT^3%g4NVg$Jvulw7D^4EalY@g%@-lR;}o(5{^C2fWmR!3LQL;z3ZlbAha%J^39Xg<?!0q_G~q&a?8-
asOPA2}ld7;gk9YAEiNkHrhv1k(lK5ko5p3X6AUHWelj!bXny{9h(4>uJdLhG|&w>0Iw1}u{PgwAk+066|e)59WX^@)Q#oN2ErI6
J1~NKQtiS>-
$ljYX@T1PH#{bncCQTuoabU`%w+EMaF*}i+Pz*n+@;s+u&(WXlg;%#k(FtTqui&an4eEY2;TLRfTuHJbdYRm&PRt^AFG_ee@ph`>
`*?EL@fBou6ToRK<0Bx-S}@I)NV*8W$NxdmTYhu)F1tpK{l}M7A8D&^ndH=9)-9D%KE`+x1$-
boW$q9Sk|1^_gF)9z=m8kQqgs$mnM>1qNE7sRE|*mX5bB|{Xp?3in|V`y2xo?8azwA*0VtLjrJD$<Kp{ZGlMK(ea2IYF=r&gEMM5
x#L(1CQ)IGAhG+T5=n<j;t!7~L!k@}f_f#l(#=N>iR`El&V=v838s$gNL;`YnkuQrlQyJWxCLPslxc9X|=GT=0)`ZhPB{pSro66(
4p&LMZlN^Z4O&$hw0XVOU4{1)?n|0gOds=0ZM?-
*9HC&N!Xpvg)u4E^i!w?via5<U3nw7Q|i_tD`=tt?<isCcAXAuapMPc@mth{!N32%Z}#p1K7m^xHnwl@~d>W#Alb9Z86eomo*Rp;
U<@vmKS#=&VMo*%F+(YTZ|SOujK(0E59klilcwYu6dV_$&sksgy|WLFmTsl{!P@|26HB|Wm7J+vXq8ZztIh49|6zH_)ePmwEd9RE
$I$iV4cvbMrNAu8Dx>awamH>g|oP6bszRc6M0^H@uv|98A2A**o*7Nm2OcW1*rl}e4#V6D^W|6TWr>!8cLXhbZj)(<uD6t*};2(-
Fk0>2a$k;$iO)AA`1a6@u({6aZ}Yy7fGLc?k-
X7|F58WxyYm4T#U!q$f!Ay3QBSrz<82TX{BAnJ<{EMlz*z@Ao%Gj*xp2p6FqHG+nR0mU^OD%oRTDqz?>!gkiyX(5=-
67nXpqP?)7c%<)mamqQr1oNySq}a{k&kB6yz=0ZC=QbxVjRVsgjX$J`FO@u3yOAc4nliko=q0?GD-
2V<`<yGf*u^Y>#w5tqf+K&X-<4c_P96gpbkdJuTVyl&RH%j#RQ)B~?1MnA#tCJHm-X$=PiXc8U7hT*oe=7OIJA-
Z6FD162AIrqyP$V@0*AH32L3rul1_amHbUT32&zLTL*GQD&NA)v<zlVQc^YrVP~NkKPaQSBAYYKP&$D_JJ_ZzxnQ=^%jyx2|w4lq
HZ@o66&l>Zv27(l!+%kNR(6V4#cJU+3E;14s6bE8?r_b5lK0SzOuW{x`Uh09cDZDao1JrZlQj%JP_?O6Be5|a_9PB45oGD#mlv7R
tR*NhuPCs(AvFgvvqu0L_gA5x{KFy(z0!09qi7)j5oh%Kc+|ZtmKr8-X;9So5m^rQ1h_YplV-
2wE?wS}VG&jFzlnJ0e+P|4Y!Pdb{WaXvEKYP&mf+yfH+`ATAEX+GpU_Ex7xh4rpXF)a^MwBf~o@^}>#Kco`YZl%FS-
u!~QTz`BE<q*F2gGHNZX_(8AJL`&eo0}&G$es1j?RRBc~}%nHjwxUb-fPj(4{)v>w<=*d~4Wx(iM)T3JX7b9CTgq%{X+)y<?}bQ)
XGbka~EFG`DEW1lIMo=o-
4eqp?hmP?p}UMgESXJP4@&PbePP30PbOTbXCqYNU?sjpgdXI%fc#!z0$^c1C{NK1r=VX6IQxmFQ5Uqt?0m&tI+}2C#|El_D|`xQw
v3f(4H%uUDE9+-yb{N-#<=HpkVDrWGZ_3sF%}?tn&qnU?fd6t&ye5DzmUPB85)pv@Y%5Dt?TBKGZ!Q5U}?y-
wLOaCGFe{kOL(nklwD{k0l_o5U)^$~a0TfUFR8jn!$}DNs40Hh+ZpS`7bma_)u%;orU+S?;PSp=;J-
f`G5lu0M0QTAx%d(#qz*E(Bd2Cj*gP^H&6kGwwJNjd7rdahzEXUTlO0g@GQ{qqF5MB4`jN;_~zlsM)cfuZZKl<E;DlXGi=8{1eE9
rF5?5xGQh6l)1g#5pH$qLRQ5Y<&ASqW+XNMP638R8#f_WE5mQz(_`X7xd&BbCuTYljZVBioci@DwdQ{l-
5hVE%x<6erAR07yXX=BX>?f1Kt78yn1alAq;UU=_#@6_I26Zl#*(x4JXLJ(Yql8jiN9@jL1`e)jM;kOoSTDX1X;ghP--P6*J>sx$
=`dVol6u>j~!c#+-6@R9AX&RQ5c?%`{7J_XjDwq9uOxX{dkNw2018kP@$81keCJ*m5W=8pmmz1YpPlO{GVS<&ew@r-
rH3}p`MhoRZo$5BOc;+TmO|<bt3Usf~>zj)j7jL{8LbBgI9$ZMObQ=m<_yNg=-*8caYoXZbRUOB<BN;S-
U)kf!YP$%XTpFZU0JEvhx2@yCJM-
=({lVxhHh~J&&P)X?rVw#ZrRr#hN$}Wc7o;0l`wqjpV{>z0{dzI(vNSfpsB3g0OKheo=qJ5RtA<PSyxWa+!asR(Q*`a$<yb%t*3e
oXMn`@BU2rCywG$k9>9p6_G5Rre@-
M#N+9E)SbJnuO0i+8`!)>09zOR{VBGmvI}$JxGh`^*sb559yc1JEfrF9I>YGak?jF<f0ziS`3enw2<~W?C3ezFVv}+@B5AQ{X|$-
K;-
t=81(MdQbr0yZ#e}Xr<#Abn%=;q8OJI}0T)Y*_A!>5HADo6hkK`WHs4)*b_mXy_Q^QOKhE*Z}y5bI}YiEQlkFqaBWF>k=zL^0M{)
-7TfTM(iLSDuoYGm~Q&eF-
<9|Wpekl~|^vg7aauRQs=6FnXxNbeV|R>^kZNaH7*^qM~Z2J{7Ui2+mP_1SgIqQCDF`zy+B<IMC4vx3<1ME8AH=-
BYev)*4O*sCmrsY10~9aJ443RiMk<0XX48~!Tcn1~%Qrdo-+RG6|Dkj|=p`=c;ti)j*-
rfNJ|4@kqR`ON_8L~~sIs2)~&KjWRq|7Ed|r$_1*W5d2?`uK)VOtodjZTasWS><PcwlO^3`j;J`l*LKp;NEf<N+dNfkfg?U&gFLG
?C``*hx$3u-LlpQH4>&)8+ceu-$7B17Lu0s073xXy^juC&_k5r>zL|73k^o)k~7$icLFdeewG&w#C(>0t5WO-f(}6AMG(xyr-iwg
G&NGC6)(%>Kye{FN8gjK9w>3SQ*zTvNkBK%_>#LCbp;btyVv^I_nXfN9y#Kuqm?HgaEkHn$;RL0`cSn&QIoQP5x-
gh*$m)Wp5*+oSZjcbJ*;^IWJcnAUFPkGgPJ9g0$N~Ya=)M*UV{DjeU81Jy^@FxsJ)&CB^X5T<yqO<Gqq)Zla2|olj-
v<IbG2NR`qu9nHPDxUsQeZMp@Nweu{T+*#2em9xA8xdfy2dToVxc4`yIjsh!DBV$vH2-
o2*f{yD&{+R1~!dtY^A5<dykPaF7h*=rjSt+2}aY65aPrJ2+7>|W;tOML@O|3X!Lg$}YmpP@7B&+U|4I1Wd#(>(>~SsW6f<TSG`Y
`;pZm@~w2JF54#Wq5J_3Tke+4wS<R;Zg_7tzXgM)&2#|V&G5nx%c_1vK#YQ>@ch@KsZPo9#^lW1@&ra@^iIHHZ!Z~I&?AD<X@q&S
i!4r``i#$ZF~*9oru>uz0_2l*mM_Xm6LnF*;iN+Ul@B^Ubyx42~uJjaOn|CXp=+)wu;4ruSg3R4HFJDT0>hkuMjp42Tq|#izmlig
SktYq}Dw8vg$&iMg3^4ii-fxMDJ}d`P&^2W2qEXVCB2*)Bw>G9n5?r1;jMQI@KXr3B$zY=~Raq2)&ZMqZZuf^3^xcKW{|}!jLVDE
$-FM$e)-~tbhH!P<O+765(A2WkGbhR2jy(`+TQ#7F;ssn-
%9+Ak`w0t;}fS6!{4;ILJlwLrmdq=E$7!t2RO3C^Pq2DH1TmPRgq*4>MgLH<2yFvc(??dqz!;9OnaHbg2#jmzdp7$ziG%6n*01K!
KU|v;$>@isoXQI@s#^xBVo;iZRKrmMw$ptX1QvH|Mf;`CqvUa0V-
~gw+F6*+;}!+wYy3EXa*#W&T@{Oi6KUz|c>=)n7_T*EZPXxF>Lu_7m}n=DLhBZ$MztZe~-
)>wAHF$R_i~XKdq@uS#XlrpsV@ByrYkjZ_&cPU@%kH?vGIZ1|h&<XOCW#R;bnabGcl8m9mL_%U|zWuj8Fgg(y&ky{%x9tc!CO;oz
iBPjMnXn2Cj4(Ct}et=ZhP15gE47K7GvS^wSGE*Zrtz>t73JgzbM7JZXE;i=xO|9X{bK27baMD-
(Hml`6vkMt9@Gr*U3}_P#JXQ8kGWc6-
4pniS<Uz7eC~4@eE=YBSia;!quC^hCTV82Zs|lk9qwYAmE)G@XhlM+a$#VPp``q%Ju=^ytmZM5Uv(0aFE9;>uql_tx2Qu#B7agt3
(${5@tTo64d=N>DpO?11UWHaj1NyBwd@UdYqK~Dlw#&oTvzxNn!5pq=*PU9e1=U*rN(`yvq#d>a*QdGY4NV|7QSKy0s1Cgbos_0%
BwX{SI+jHJKMf@H2UD71yD6YzUHJrNJ+`+OL?u~liE10LMo$<4B|eAOAzG>_D%{B=A;hADus0QBPScnA<>uU7RnAAkdGXj5h5}I3
5@gtDRiK-R?>0$3i0Vh_BHp@G*ScSeC|}DHkJjZb<5;;!9inlk)U?v1nS8FLrY^yCse{=|5I9d?23fgoF1oK+vh+zQYD-Nz%EbYe
p?*=ZU6mQ@+jnIz#~Q5e|2zIy44pRT#(SiwD5oI=Nuf%b69NYm{hwzw;<`8}SOo%()+NUpoeg`ZHnX33+WS2pO8bx{X<Wt3qz+_h
g&Z%78H9Qf$yz-oG&sQr*aCX9A$08i2l2z+yo69?Hx{hM0JNm+ZBnPW)$M;!Go(PqmDcjftUO^tmOuTDBE#Mutu14CqJ=oZb&@tu
TK&reZ3kCvcZ|_LBnIzJu-K7K11Q-
2WlT1gokb_gbo7)9t7SrgSCbF#Qx=o>54ZlTEfFj)964yY3V)7%$kqZ*VeWM;l!te(df|gSc`q(3ZOH0>>0idtLo?rNQ%*<dMOTn
j038?#DyKuSx1Kp5A3fBLd0~S&S~a!D!+c&56eq@b&(<)3XUw(4z!V`j0{Y~_SR*ih@$Eq39#-
Cexz~e++WIyz@X)yHUM~YUy`oL|Te&k^lU&qRzlibbE88dRU#0`_+)dMxqNlcN&xj4vjtCF6V|3@1Zi(BxZh8hDfQ`JIR-
U2(6K=yN;rHwC5?sd;fgsU0rvotxI=GTJr&h?Bp2?9OJ4+Sd0roz1!~i<X9%z;S^A_!H0z7d#aGS&N=YLAl5_ylYr?}xw4AxAFMZ
EdRdJ)EF^RP>@R5pziVaPR@#Y>8BEa^a|BwEV=M7FlQtxqs;tOBK21&m3r(g>4~3lD{26CGj2L-
yv&&`+)@Kg5n=+5uw@<>`5=d>dli8CoT*5qJOEUcyD;mrAP$u%x4hn7e;$J|g4U!_j{3LFUK#RtS}V-
ksl*g{DA~5>i0vqp=bMZs3584=^HtNAO5grQ8ZJ+9b{52mm@UI#BM85$&Mg4g~sL(&JMoqOsH8aF9>S-
&PWV%Db#{M9T5n+AtBa^bl~<3<3cXB|S&n^t1kiM_H`fF22X%j0kP97AWj{_@M|^Egti>76Qj+rXnUTt&7^x>(HOt*3;MhHYaIZv
;fB=mcYykcEPbq`?M<vPd#JmiVgIILuj^9bIH61CW+Q3oQq($Dzmr(3+}D_#&r7nuPu~pSZ9VKicUo_-fRnJ68rFL2TlY7!;))9b
<`r!H}nWeZYdv!5|<=EYKab8YYw&4^coBdsv8ljb4dvuEY%-
02TU)xNWR1Q9*Tb6;$0H63!+)jZkxPsEXdsLPDYdAeFjn|bEJ3VX1)Q9Jw*srhuYszH<XMSAH(FhbBj;-J1w{aJm%|q<Z-
gw@n`TtlL3|o{P`@2evRH|qvt4I1E))5;*?w6Uzs#t_HYF9*`*j?H@*gFS@%~Ge=~1uuyJX)Qu6|EA!pYP5}F=l&~t|^gW<*3Zjb
8)l6fsXN+s_eM8pH@Tko7^MiN`mA5D2?1{ioHHiv<9ORbefoRB*O%LryLrWDT5R376XsLTVfc~g(w_-lyzHEM>}Nehl2j~*r*!LC
r|I0JSMl3I+JW!hq5Vw!;z9PEMcuWcSiR$&z??-HlH?9l7c9I?53WVETYxUAe2um1+>dev&~Y%k{JdtBhBlRA+-
wH+;R)lES~7yVTl)_Wde1{Ol~1?&MDxlKGNF;tjpa8q+=3Jhysjm5+WvE=1CZ{I86xqxFVWRFh_jPV01g(PMN+Fh@>H3%EsOwQ>k
Spx6FoCQGdaf>IE2_%f_R~T6m-^GjhV!T)0j!d<kUrYFIC1GUGrB<2so}PTD!TnU{-DNQk+7>Vt54WL>|C-N(YIluEHrR-ZqY+f7
B4oTFal0Y)W8|H%)-Pj{3@{PQYp_ydJegj{1&P}(3yd*+Gv{x!u6G_J=~iA$^sYI1Qwpy<TO&0D35v8-
S5khQ$4)u+n!sNQO%D?p7l(YbNbEAyuya$~Oy?e7<*GmuL!JX90g?ttQ9dLgLXqKLmBiQAG(og@L1xm*aV-
0CBbsqnD~*yNw{;+3qvOLEa)XLDP)X#nO;NUM%PtwjrG^rD)RyR&3Vn^61x`@UK*|fHa#5f1bVG=vM^v^|aKxhXl>V8uri#jF*$_
+Ve_jzWG8buxz+j0H6=9%G(3_Xx7e%Fat9boK&uajFs~vP&DEFw7jY64XQa5u30irU5;DtV`&*M_|EZKrkl<cjz0Q@N`N|JyEBdj
08hB)_{o%{mffKAg6paGNrrpJ6T!#C3cP7B!=z9RbN;40p@V&8oC#QQOqH9-HaP`?pO`U3nqw-E_a{u^~!E8nf$f7dU6ju9u2he!
3YPn3_pTu*OXJB?@p5Xf>yj|7MBe#MzCQoL>!ANLMdb@UF1FQn>^^X&Q=^vXO~SGksWY`pCy((mAKfz+ibOUL$UEJDLgs7H^LInc
EHgRIE|Eh&mu%hp!A?}uJjUFyG%c^sO+$DM0q3bw$tBW<?jdk9E1wdtke#QwnQiL&*H@$*Lct>y0BpAoHrJAlo}V(S3<JN(VY9O)
-)Z<L$K@BlC{4EoL7`nB1tN9Af6;9I<yml^6^tWR#N3bxfd{&x@_d=z|an912p#wwZc?3ZetVEE^KKW5*#6}=&8c1BmN;AEV#Q~C
PiIL#Vzx%0RxzoWzkpy*?`B(rPW*NYqJR0M#LzlTzVKYEW1!4N2*A<Y(GC@Oyz?i?(#Fyx+2#}$LzV=jk!nXU5-
Fj+*<BTDacct)x8b@3WMIrgsnbvGV3pKT#!b*|zNhU3eDp8->l=c*-
yfxZ0x$Yejq?)<7htU?G$V_`w?g(h77(1BvOkPGS*AWF*>QtqHx!JhIV$hm%f+!o{s-
hx{;a)pAm7udNI$}4MFL0jvmtjM|jn@g~i!2$wtSJaB^#Mn$^MT3%;y?;U63aF7tOm99$FY-kv1#%w`egTTOsG2h{aJ+(5_j4Kh;
euEij>g7O4B>wWr`*}6)qeF5APs5`22izAcrI^lUSHK4@7PaOCi00f{={ttN4XTN77{{BH_9Op1{`!go2pS$MPUAXeB;Qqe-CfWs
Aqjq(L4rDTptxsK97T#mFPwN)I6L*^4x=G6E)xIqDn(y(g$E2Dm5fFl>v=CR_x0w?_YO@TMMb-
H+vyKAuLWadu6Ns<({jB&CnR{kzG;CTPKMh|L;*IcgL~{Hr=_=2UqD}?W%YD1k@LbQKNnq_YKd52%A=4?Ln^|s)#YvyFxZ%vWZ`Z
S40k%%$-)+#wi*qLLc0f%*%c3%MN2L1JO~|{r<DPD;J-
mt@0oORtz7la*zNc@;cmsSpwKZCGinm2|Nj9g7NNb>qXrvyyKWC0sKX(#Z15X48(^BkwXc(E~yj%ao{245c<NxRfj<j69`$E!t`J
(k2<elQ~@s;ptsE~>c<_UxlYlmdx?~FlPEvW?xeYUvy?tl@%CT<=rfRbu1>Q|8XWj(r7L6GoTzZV#j0oDqg<xE&t;3_M`Aw7PVzN
=HL-sZ_^@yv7G0Apl>V8%7YnElAVRw~E3*?y4m+{peWgy1&oxDC&SrZS2u(+j-beC?Du=f-@YuwOdm)-
zbA5lwVdLB`vzMD4Y5Uo^)?Psj7+~GbEfeS47D=dlMY5<9-IeO*TqEFpEfh`-LZy=F4Admqpsa#3A<2rWsOeZCsliSKeH&4-
1U6ge>&T{5F4M??qm-E`;s-
{64bHUrLf<Gb9YYi0=ygFul9HH$Ukzf_6UeFV7w4oi@4&9GkaUO~C+}lpq1KmOl@7Qg*f270r13e2hZ3zNH4GlXMa6<L_vU_*ige
_)aI`=GpwO^cSTdM_xHmz$>AE3h9;I4)?_7Kks-8xTZx6ghd2}%>Y#CG>tx5_C%KUX;7791L_pIFu4GoZCGw4@GT+-
}!dm7H;U>Q7c4DE^fHN=fm#H8^rNd<n{pkbh<YC$<c7D?$pnWi(s{puBAfVSg#>Qmbx9&yHPTuTion&l(cfU1as)#F$6Crix1Uc4
<@a}>vMOaSZ2tKDWKRpT1dtX;3$E5<Y*$OA^{>*J&spa25omZyDeY>y83&DtFY@LyjRQ1)MH_&{=_*Qx?Y_NVZ)(QTJ1va&K`A&D
*Tqf!;Vf@#*Ai#F=1#Pd@dxxb`~`^r1sszF3KwWQ!+%E5~1kHg3kV=~E|EukSsYUjz&xLW7~r{2Jc+y%xCKVlO%@~l@IwZaysE%l
<BmIB}sNcXT(ioXJCcLa0iIdgwQw3CHacGU%(1P)$27_~<_RpyMA@HYJroIalB_n)zpg<0b}+*dZ6+q(osnUMW#%XMAsBCXYCtLl
cRVVL2Ol0C1J3*I6!m8i-e-{;m$p^%<izTs6-
*hvoUUs(CH`WA7CvcV~B7Gf)uQYNf{{9m998nn5eA1hw}v%#0h{#Hk&GKv_pN{xXugUdUa3Bg}ST`pHt$0U4TgoM;@o_P90tdCXB
nb<?Ji*3|kZ(pKBv$cI6*2k8N7&&SlNl+)5Hc8dSBP}_jN&^;NC3Az4uv&Te?3xrs0XBQ%O`uDqLYu_s&&&YZ(FPu=F5~ul9z1YA
w^8eUJvXvYFb1U#rFhwLQ0HLF7>46#*6L`77vXQTh;hDfA)ALzlyQ2!bj_%I$9JN}ID=lS*mAJm_gcb}7dvlt-Pxx8HrgXl3KZjN
`;9rj{urpj`^Enb(+01Lv5*cg?Rd2Wh+ITOUGw`a6jEnilxeN6D}JXhYvJZFWEJjzf^*vbe(TC~9Xr}{1^lA`b!a1!6t-
tTq=Q2&b?F|4QzZl|JxbU_XNVtnO}f!5Srptfi2qaLM5PA3WGJ)cw^2CBN*A5w-
@AR9`mSMQ;q~sAJ4q76(H2mMSjnQ}96)rGJ0+ViSZ;pq=reZ(;dLGJp~0SjOfXK*oALhuxfR_F<Y-
rzzoK`+9mcE^18ZfKQK{&ub(sbJT@#wmA7cSBO|n(@9`z7nqFlkdM!R^kPxQaJnbCaCbwoAW6dzD2Ncz=FM6QTo`)1{`(!eZL(TZ
1pzubk7$p-
==F>jwX`i^MMjJlX$fM*^TBkSf)DlR#YjkzWifk3zqAz#xdydBwq5<xKUu<D*e)`B78s43VjI#hf9DMr&5D0O3EFOIE_Dqk)3a>~
kqw&D}+-
`Vg>*ZkWQAQA}V1xZ&I)Bn}uc~U3Qmg3m;86Lp${fhFOrVgm%Z4}b0L&Gr43};U0h?T!;qqB=<n9uEA_joboi!64q?xMuG0dGWGZ
VjOWsCt^p6G|xgb+Eejf-kei8$Y+cg}Wz=civNSPP+=7ezVDDdNLvH5r<<w`x#gfzW>TND1=mBbVC<aYv3KJ*!=V2v$j6SmfI6B=
yit`<wUY3+96fd<$48#;LcO6du4{&=`0GtrApD9_NF_H!gvX%u?{!A3SQtM2#=)3U=xC4w_t@k_QexH<R=*eWZrd7nTNCNmy4~yM
L_o;C85LQS^r6U2Yeojc2StZ`YU=wtrYTlOx5`=Z*e{4i7D!si$c`iACh)1x>2%B$qAQm^~Tz-
LTOQf7j*?O7OJd&@dJy~RJFcut{@Ug=JJl<=By^%oIsp+<AcL8=$;Q(JWl}}_r#@=BKVmZ)~aH;(#+&X&K5@&f9-9gXAtj-zii^y
19?a~Lr2S^eYfhT)>#rbqCY#(-cHgGE5}O4Z0)Y-
9|jL71U47RJz%U1)~}6yni0ZY17??o;~YGX9R@rap>HmfBFGNkRugnpUk=@rJgwOIR}$d8LcYc!=7J0$1Il+%rc7$YVgv}?7ybd#
@L*@=O!C$#0On`h6l%C^`(TRZ81bMgkMY}DKyf};Aszj-gLsB<?j4SDd7Z2);XvKuoc0$#dKpe}E4o}EaHJNY`wNwC060M8GdVm%
I?vm7G*y14<8YR)1LFQoaVG_0a9|=rm0i1D;RgVop>j)6dCHzL&V`^Baq)=DSG*c!y;;u0VE?UtiAU4gjU?g+(&m2l$u}VvHz~G1
iw4_Gn>!ny_Y{L(M|o>$us0m^Ii&SqX|5}GAd18+yVeRV9`$=*(C&hP@lSODP*(v)hnGOEWWpkR?v32!DYSM!E$OjS+rTN2j%sj1
&rBGZ$$ehE+nBjhrQq#J!}YmcFbyL-
Y^#B+YG6HkH%m|(d|pGaN#+t~a(#8!j;aM507;MMB0a2VX5k=D+`<#o4o~l>VW7^E$8YJQCu48oK}#e5*$1bz(Z$cVNBPkZj;U>p
r|R)LWI@FUTc*7J!2S>DbUnv~{Pzwfa6C@D9|_zAPY0X7eapa_xUIY|7D4;Z2agxzuApK#u&&4AH>h9(S{m^W=9+_Svg8}P+_G31
bVexz>Xah+_dJE~3!6emn_p|DmVarA0CH-}8HY9pKMZbj<>vTq<qLQM`k5E%hZ+GH%-
^3EZecx(5M>v)#6T1JIPQVr6c^Z)s4;!ohqQb`>YR<ku+iZe_39MH+;NJpMqF4E3uT{!)kFprfbDSmW>5MM+s@;`X0&V1mLQq@_e
@P0YF_k5Bv5R|5qWOA4UDVpHwSVv&%r7-ZER!tQ1BraO3~zM1fYB;Y$|H&goErTrl-
^z3{bmTN0A@v_f1c5d>u!_<}uK3+70?}ersCOMvX#XM-D|D+d|<-
?X~UNt@VB3i>m$y8M(aOa|8iT8K~uC7U5{)4(UU1Ca*zjb*D*!OIx7>fUjetYz2*hb?`)OZ5{Be67>HKu@aWC=Q4>x({VoBUM3k=
>d1(lstqsLXaPs)6^%USkR7lUs?d<a2<gk7Q<wdj8-LW*WeGTPedxHC48GFfCYGEJ?%w7goHMJtbS<-
27?0%I=qStAl1rYN95SX}y!^Ws2#oGOnNUBlA2(u|BCm2w;Vq?)Ev1JiKzUwFnfRCgMbCuxlO41B=<}-
(DWWr$(F2BHHj1rLULT>4OnQWZ4M`G;r{QdO6<=!vd!6r3qA>!;`uNr+MPqfr4kKk{F;i;XEjj7Gi<Ni_l543fL-
R8aDe#+#Et`+{#PjQ6f>8HRVtf-8f&m6#FN{he0pjJIp*Ac*&JG;pTg{4eRS`abP2?n{e3;PF?W=5FWUiiwEgRRbDDn{G_`BvQH-
t5o?p3{<reJu*Yh)2i7-L4n4b?=5@S#$Nmb6;-N~FZ;z*kx$I$`tQ9FzmzjC{mZw-ApE2@5*r4`Sstg~qKJZ`O!4H&eeLNLRc9>0
+a4(Z=vj%_%QW&P_LlMsUX~WhOBRdEr;bSc_|~<=9XHT|>=Wf^sF!Kso^7Lyd%ZmuXp64BTNigeZa*Ld7td`L7v~VmdKczHX*lf(
LV=sV_+0vLYZxlD%)|L6iC`7mv0&CUfTeIYkX#>_MNe|3A`V>(bZbn)?G{OyX}v*1LRl(1~sYz57JUalw6q)rOuO{s4t&ge=55k8
7al3nN-aqiu}pOgQMBKf#H(lmPl`zT2GRpy+i2+PG4?Iw)jXE4EAI4kc)0_*@+s3g|%PBwG`;txNUf{lBJ<Yx&>qSbcAz-
S9Wd;E+ktpUmk;t4KhnH14*Uq;Rmrl6U8xQlrF$HM)TtA$QmrzxX@`hV6;sLZAZ-
d>8afC4`d~s8^a+KBSKJ_pd%M(CNHxO>CrxI*J)&e{_%_SJT_pzj#M~_*QP2>gOjgp&CzG<Txp$4Ago>B`Q&41k1_?pd9M}onj#k
ds@XIFu5aFh%HNrbqmNurU0qyj)o%_^2%f8H(T6H5Yg#+Lm!Zi0<RNuWS1Y2`uH>}IF|cNrFk0K-
s`3Ju@AiHcYi)Qnff3r6mkDo+5t9lN9AiE@e#Yrao`S9>aJkN`Bzb%1>Gl|!AaBJ>6A57iqVqQ8ZFJ)0<^@s$VflZhdXMD@|sT~g
wz|t{mQ=JxM7L4SsVE7{h?5d5s|SIBSGFqk}c-U{<od;z7g7uFY)5F60KV{FtpfSpyAFbcPoP=AgY>b5V=EpqXRTF0i6MpH@iB3-
?S(<ipZxho4jDr^##h8&(@v`&x_M|cTB=yN)Cc##_r?AasCHB?AvOAZ9e5hz_M&-B1m-ra-
`EZS{KOT1&O=w+;jG5@V8CGUSDhv%^FqrN}9(?lq~MvB5{v$a4N3_2GWzf^`fINL1N`8lTmL@$V*(c*o#c~!7B+hOXSf8CmaIm3m
9cKp=P*-
G0yD<`lR<xbYo}pXFGz9S$q<C4VCN68KFz`%eA=nvE&tdj%reF=^pe$Pc5nt95w<>10hzLOMHLFl<pE5^!(%BTrmf+w+~}FRL>;A
p9oBF4m!#cb;ANResncn=AppsM4=O+Bcbg}GbPOBZ%IcMz}mBik7n9a+|U0b9KvJ7ex!hZJt?4uTWBawu^j9snw4VA2IA0Kv2`?}
ND``(b2;t}&?Znc?~1@2hCVW}oV=B4Q-_YauIFQCsumdYtLgD?QyEu;+AR-&$38qk&TF(>bQ$7?$-
%2Ro8OizWiw85G@T<stpA^z>@?`kU;=L^`F~+#Jk@oKS<5YV({>rZTPQ&vPiT}#L%Fq~9<y7S1Vxnl9i{JaK1OU;?{l-C#|Xl*k-
+WJ*}gT4?>v3@8%uX{US~LBF2Tqke8Jr@MvA>ZOO<T$Eze9xuW$Mi%QgHrZfnudU9L;-
5bIyLD~udQUSOdrZ%&aQqttq{Eq`$09Xp}ag7MiO36oK+Cwyc41m#~4h$X~CRt2261--RKsXjVJr25Q!3GdIx+9jG~eGSk|^#x*E
Q2Q-<!S91Ah?9wnf$I0O`K?2kg~-
K&<x8<@(QPxB>e~wxXaoi@N*=C;HetkPDxN+MFVZ&B10_L|R+uLclJ&U}CPza+Q68}kRUC}j>w0zc8f+!k7>$#Qaldp)g6N}1eor
~XZQ!uTY&!MYol)15(UZ4lO!~NW_v<80Olti#NC)tr62c9OW_R*3*}cHAnIjAO$)lpn$VP>E5faeQ`pcV|+huTuZk^iLr^Jbfe;x
yGtWhnydo09o<8(2-
I^TM+7yCw?CHD3S;CzMRthZB6N}yCimvQhWHqZkLYqhzP@>lF75~vc1I=H0o?L~6=DZw;)@E2Bv9LtnovqJ9TK2?TR-Cf&~BM84@
;drg>H(cv27LMKAlqDdU-
H1wjuax&L^J9k|Ww71xA`>k|Onx^KL}Y3=8&Dyjmox%Sq|Wj;ki+8Cg|$Be!PDEGsS4Jnvkc55FL;P0sy9o4%ESWaY9+>3a4M*>Q
$}e300000M<hLQeqqwD00HLR0m0D(|2(qAvBYQl0ssI200dcD
"""


def huella(d):
    return {"crc32": zlib.crc32(d) & 0xFFFFFFFF, "sha256": hashlib.sha256(d).hexdigest()}


def es(d, ref):
    return len(d) == TAMANO and huella(d) == ref


def registros():
    blob = lzma.decompress(base64.b85decode("".join(_PARCHE.split())))
    n = struct.unpack_from("<I", blob, 0)[0]
    pos, out = 4, []
    for _ in range(n):
        off, ln = struct.unpack_from("<IH", blob, pos)
        pos += 6
        out.append((off, blob[pos:pos + ln]))
        pos += ln
    if pos != len(blob) or n != REGISTROS:
        raise ValueError("parche interno dañado")
    return out


def main(argv):
    if "--info" in argv:
        print(f"Parche de traducción de YSL.d88 ({REGISTROS} bloques).")
        print("Contraseñas que teclea el jugador:", CLAVES)
        print(f"Disco original esperado: CRC32 {ORIG['crc32']:08x}, {TAMANO} bytes")
        return 0
    args = [a for a in argv if not a.startswith("-")]
    if not args or len(args) > 2:
        print(__doc__)
        return 2
    src = args[0]
    dst = args[1] if len(args) == 2 else (src[:-4] if src.lower().endswith(".d88") else src) + "_es.d88"
    try:
        datos = bytearray(open(src, "rb").read())
    except OSError as e:
        print(f"No puedo leer {src}: {e}")
        return 1
    if es(datos, DEST):
        print("Este disco ya está traducido; no hay nada que hacer.")
        return 0
    if not es(datos, ORIG):
        print(f"ERROR: {src} no es el YSL.d88 original esperado "
              f"(tamaño {len(datos)}, CRC32 {zlib.crc32(datos) & 0xFFFFFFFF:08x}; "
              f"se esperaba {TAMANO} bytes, CRC32 {ORIG['crc32']:08x}).")
        print("Usa el volcado original sin modificar (ni siquiera guardado desde un emulador).")
        return 1
    try:
        for off, trozo in registros():
            datos[off:off + len(trozo)] = trozo
    except (ValueError, struct.error, lzma.LZMAError) as e:
        print(f"ERROR: el parche está dañado ({e}). Descárgalo de nuevo.")
        return 1
    if not es(datos, DEST):
        print("ERROR: el resultado no coincide con el disco publicado; no se escribe nada.")
        return 1
    with open(dst, "wb") as f:
        f.write(datos)
    print(f"Listo: {dst} ({len(datos)} bytes, CRC32 {DEST['crc32']:08x})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
