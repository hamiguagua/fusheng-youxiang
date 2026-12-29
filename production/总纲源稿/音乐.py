themes=[
    ('浮生有相','系列总主题曲','双声部对唱','约 4 分钟','从河岸上长大的两个人，唱到水里那两个孩子。阿照唱纸鸟，阿衡唱木马，最后两人唱同一件小事。','箫与木琴在前奏里一问一答。中段铺开低弦，尾声只剩两个人声和风。','你把木马放在岸上，我把纸鸟放进风里。','我们一低头，水里还住着小时候。','总预告、全系列片头与终章回望',gold),
    ('纸上身','阿照篇主题曲','女声独唱','约 3 分 40 秒','她为每个人留好位置，才发现合照里没有自己。让她在歌里第一次说出想要什么。','毡音钢琴、二胡与纸张摩擦声。前段人声靠近耳边，末段把伴奏收空，留一次换气。','我把笑容折得很齐，把名字折进衣襟。','等到春风来敲门，我想自己去开。','阿照人物预告、季末片尾与独立音乐短片',red),
    ('一身轻重','阿衡篇主题曲','男声独唱','约 4 分 10 秒','他用一辈子回答别人“我来”。歌里留给他一个无用的下午，什么也不用做。','木吉他、低音提琴与克制的鼓。旧表先带着人声往前走，最后一段让人声走在表针前。','他们把山放在秤上，问我还能扛多少。','你只问我，今晚睡得好不好。','阿衡人物预告、中年转折与季末片尾',blue),
    ('恰逢春','平行世界主题曲','男女对唱','约 3 分 30 秒','两个人在不同的院子里唱同一个傍晚。没有需要挽回的遗憾，眼前的时间已经足够。','尼龙弦吉他、竹笛、木琴与小编制弦乐。让两段独唱在田野相遇，最后留一声笑。','刚好风吹开了门，刚好你手里有风筝。','今天不用赶路，我们跟着影子走。','平行世界片头、番外片尾与特别篇《如果》',green)]
def music():
    cuepages={}
    for i,season in enumerate(seasons):
        for ch in season['chapters']:
            for episode,shot in ch['episodes']:cuepages['《'+episode+'》']=28+i
    cuepages['《如果》']=26
    for pg in range(2):
        section(18+pg,['四幅海报，四首同名曲','一身的分量，一整个春天'][pg],'第五卷   /   同名主题曲',
            ['总主题曲和三部主题曲都沿用海报片名。人声留给预告、片头片尾和独立音乐短片，让故事发生时的停顿和环境声有自己的位置。',
             '阿衡的表针原本一直催着他。到了《恰逢春》，同样的拍点落在木马上，变成孩子们奔跑的脚步。'][pg],level=0 if pg==0 else 1,size=29.5)
        for z in range(2):
            ix=pg*2+z
            name,usage,voice,duration,idea,inst,ly1,ly2,placement,ac=themes[ix]
            y=191+z*271
            line(L,y-11,R,y-11)
            pic(posters[ix],L,y+6,148,222);jump(L,y+6,148,222,[1,8,10,12][ix])
            T(211,y+27,name,23.4,'song',ac,k=1.3)
            right(R,y+25,usage,10.5,'bold',ac)
            T(212,y+49,voice+'    /    '+duration,10.75,'text',sub)
            P(212,y+75,idea,296,11.2,17,'text',ink,3)
            P(212,y+122,inst,296,11.2,17,'text',ink,3)
            line(212,y+169,212,y+207,ac,1.65)
            for j,ly in enumerate([ly1,ly2]):T(222,y+182+j*20,ly,shrink(ly,286,12.7,'kai'),'kai',ac)
            T(212,y+235,placement,10.5,'text',sub,maxw=296)
        line(L,720,R,720)
        T(L,745,'音乐提案    以上为演唱与编曲方向。色线旁的两行是试写歌词，曲长为建议值。',10.4,'text',sub,maxw=462)
        foot();end()
    for group_id in range(4):
        mc=[red,blue,green,gold][group_id]
        cur=moods[group_id*2:group_id*2+2]
        pageid=20+group_id
        begin(pageid,'原创纯音乐 · '+cur[0]['name']+'与'+cur[1]['name'],1,cream)
        band('第五卷   /   纯音乐曲库提案',mc)
        for j,g in enumerate(cur):
            y=97+351*j
            T(L,y,g['code'],26,'it',mc);T(79,y,g['name'],27,'song',ink,k=2)
            T(164,y-3,g['lead'],11.2,'text',sub,maxw=345)
            line(L,y+16,R,y+16,mc,.87)
            for k,q in enumerate(g['cues']):
                yy=y+44+77*k
                T(L,yy,q['index'],11,'bold',mc)
                T(76,yy,q['name'],14.6,'song',ink,maxw=133)
                T(217,yy-1,q['inst'],10.9,'text',sub,maxw=163)
                rate='自由速度' if q['rate']=='自由' else q['rate']+' BPM'
                right(R,yy-1,q['duration']+' 秒   /   '+rate,10.3,'text',sub,maxw=119)
                T(76,yy+25,q['shot'],shrink(q['shot'],125,11.2,'bold'),'bold',mc,maxw=127)
                jump(71,yy+8,138,33,cuepages[q['shot']])
                P(217,yy+23,q['desc'],292,11.1,17,'text',ink,3)
                if k!=2:line(76,yy+52,R,yy+52)
            line(L,y+251,R,y+251)
            T(L,y+276,g['tail'],11.5,'kai',sub,maxw=466)
        T(L,751,'点击彩色集名可回看故事。时长与速度为建议值，BPM 表示每分钟拍数。',10.1,'text',sub,maxw=464)
        foot();end()
    section(24,'让音乐在杯子碰响前停下','第五卷   /   配乐落点','同一张桌子可以配出两种生活。先确定最该被听见的动作，再决定音乐要留多少空间。以下为配乐示例，时长可随剪辑调整。',ac=honey,bg=night,dark=True,size=28.5)
    for j,(tit,sd,code,bb,beats) in enumerate([
        ('满上','阿照篇  /  约 60 秒','C1','杯沿',[
            ('0 至 18 秒','筷子、笑声、碗碟和转盘声。没有配乐。'),
            ('18 至 43 秒','抽出低胡一轨，杯子在画面里停得越久，低音越近。'),
            ('43 至 60 秒','手掌盖住杯口，音乐抽走。留一双还在夹菜的筷子慢慢停下。')]),
        ('随意','平行篇  /  约 60 秒','H1','灯下添筷',[
            ('0 至 18 秒','沿用前一场饭局的环境声，甚至保留同一声筷子落桌。'),
            ('18 至 43 秒','盖住杯口，谈话声照常。茶壶转过来，第一下拨弦才进入。'),
            ('43 至 60 秒','两把琴轮流让位。斟茶时压低琴声，让热水落杯成为最后一拍。')])]):
        y=198+j*199
        line(L,y-15,R,y-15,lrule)
        T(L,y+13,tit,21.9,'song',honey)
        T(123,y+10,sd,10.8,'text',mist)
        right(R,y+10,code+'   /   '+bb,11.25,'bold',honey)
        jump(361,y-7,148,30,soundpage(code))
        for k,(t,d) in enumerate(beats):
            yy=y+51+36*k
            dot(48,yy-4,2.2,honey)
            T(61,yy,t,10.6,'text',mist)
            P(152,yy,d,357,11.45,16.8,'text',ivory,2)
    line(L,579,R,579,lrule)
    T(L,618,'一首配乐，留几种用法',18.7,'song',honey)
    for j,(s,b) in enumerate([
        ('给剧情','全长版保留起落，另做 15 秒与 30 秒短版。需要延长镜头时，接中段循环。'),
        ('给剪辑','分别留出旋律、低音、节奏与环境声。纸响、表针、雨声可以独立使用。'),
        ('给系列','按人物与集名记录使用位置。同一段声音再出现时，先想它唤起哪一次记忆。')]):
        y=652+j*38;T(L,y,s,11.4,'bold',honey)
        P(110,y,b,395,11.4,17,'text',ivory,2)
    foot(True);end()
