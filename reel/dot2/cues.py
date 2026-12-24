# python3 dot2/cues.py : writes data/cues.json, the moment of every sound in film frames (30 a second). Run after changing WARP in film.js.
# MOMENTS are on the scene clock (the numbers used inside film.js and part2.js); FILM are already film frames (T8 and THUD in part2.js).
import json,os,re
H=os.path.dirname(os.path.abspath(__file__));js=open(H+'/film.js').read();K=json.loads(re.search(r'WARP=(\[\[.*?\]\]);',js).group(1));END=int(re.search(r'const END=(\d+)',js).group(1))
Y=[k[0] for k in K];X=[k[1] for k in K];n=len(X);h=[X[i+1]-X[i] for i in range(n-1)];d=[(Y[i+1]-Y[i])/h[i] for i in range(n-1)];m=[d[0]]+[0]*(n-2)+[d[-1]]
for i in range(1,n-1):a=2*h[i]+h[i-1];b=h[i]+2*h[i-1];m[i]=(a+b)/(a/d[i-1]+b/d[i])
def pace(F):                                                     # the same curve as pace() in film.js
    i=0
    while i<n-2 and F>X[i+1]:i+=1
    t=(F-X[i])/h[i];u=1-t;return Y[i]*(1+2*t)*u*u+Y[i+1]*t*t*(3-2*t)+h[i]*(m[i]*t*u*u-m[i+1]*t*t*u)
def when(f):
    a,b=0,END
    for _ in range(50):
        c=(a+b)/2;a,b=(c,b) if pace(c)<f else (a,c)
    return round(a,2)
MOMENTS={'msg2_pop':13,'zoom_start':32,'zoom_end':46,'glance_left':39.5,'glance_right':46,'squat':50,'pop_out':53,'falls':61,'splash':75,'bubble1':84.5,'bubble2':89,'heat_start':93,'eruption':104,'steam_full':111,'grapes_land':120,'look_left':133,'look_right':138,'nudge':140,'squeezed':146,'drops':150,
'land_T':165,'jump_T':170,'land_R':176.5,'wobble_R':178,'jump_R':184,'land_E':191,'teeter_E':193.5,'pulls_up':197,'jump_E':203,'hit_K':208.5,'slides':211,'thud_E':217,'crumb':223.5,'squat_big':227,'leap':232,'summit':240,'doors':[243,245.6,248.2],'floats_up':254,'ghat_rises':262,'calm_from':284,'calm_to':316,'sun_sinks':318,'dot_again':328,
'map_columns':377,'map_rows':381,'map_full':396,'button_pops':404,'pin_off':407,'jump_to_button':414.6,'tap':425,'jump_to_1':429,'stop1':440,'jump_to_2':446,'stop2':455,'jump_to_3':461,'stop3':470,'jump_to_4':475,'stop4':484,'jump_to_5':489,'stop5':498,'ripple':[501,503.4,505.8,508.2,510.6],'map_folds':517,'map_gone':531,
'letters_Nashik':[531.5+i for i in range(6)],'letters_Tourism':[534.1+.85*i for i in range(7)],'letters_com':[544.5,545.9,547.3],'dot_lands':535,'peek':549.5,'squat_com':557,'jump_com':558.4,'finds_place':570,'line_words':[579,583,587],'shrinks_to_chat':606,'reply_bubble':612,'reply_words':[620,621.4,622.8],'ticks':624,'jump_out':637.6,'swipe':637,'new_question':650,'lands_in_question':655}
FILM={'lanes_grow':355,'at_crossing':361.5,'sign_lands':367.5,'thuds':[397.5,412.5,420,427.5,431.25,435,438.75],'crushed':442.5,'silence':[446,462],'push_fails_from':463,'push_fails':472.5,'push_two':474,'cracks':[478.6,480.2,481.6,482.6,483.4,484.1,484.7,485.2,485.7,486.1],'BREAK':487.5,'pin_drops_from':505.5,'STAB_map_opens':517.5,'END':END}
E={k:[when(v) for v in f] if isinstance(f,list) else when(f) for k,f in MOMENTS.items()};E.update(FILM);json.dump(E,open(H+'/../data/cues.json','w'),indent=0);print(len(E),'cues, film',END,'frames =',END/30,'s')
