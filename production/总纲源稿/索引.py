def contents():
    section(27,'八季分集索引','附卷   /   从童年到晚年','横向读同一年龄的三种生活，纵向读同一个人的一生。点击季名直达分集页。各部独立编号，同名故事可凭部名与集数区分。',level=0)
    for j,(n,cl) in enumerate(zip(lines,accents)):
        x=[174,311,445][j];mid(x,203,n,14.3,'bold',cl,k=.65)
    T(L,202,'年龄',11.4,'text',sub)
    line(L,218,R,218,ink,.78)
    for i in range(8):
        y=240+i*51.55
        T(L,y,'第'+cn[i]+'季',11.2,'bold',ink)
        T(L,y+16,ages[i],9.38,'text',sub,maxw=83)
        for j in range(3):
            ix=i*3+j;xx=[174,311,445][j];p=28+ix;s=seasons[ix]
            mid(xx,y,s['title'],13.55,'song',ink,maxw=118)
            mid(xx,y+16,'第 '+str(p)+' 页',9.25,'text',accents[j]);jump(xx-54,y-19,108,46,p)
        line(L,y+30,R,y+30)
    T(L,660,'分集页怎么读',16.8,'song',red)
    P(L,690,'每页一季，三章各三集。集名下方是议题，右侧是画面提案。页脚可以切换到同一年龄的另一条故事线，点击配乐名可回看配器与使用位置。',466,11.65,19.8,'text',sub,3)
    T(L,751,'《恰逢春》保留前期讨论的对应故事，其余集名与场景为本版提案。',10.8,'bold',green)
    foot();end()
def seasons_all():
    subjects=[x.split('|') for x in (folder/'分集母题.txt').read_text('utf-8-sig').splitlines() if x.strip()]
    assert len(subjects)==24 and all(len(p)==10 for p in subjects)
    for i,q in enumerate(subjects):assert q[0]==seasons[i]['title']

    for i,ss in enumerate(seasons):
        sidx=i//3;tag=i%3;ac=accents[tag];n=28+i
        bg=['FBF5EC','F1F5F3','F6F6E9'][tag]
        begin(n,lines[tag]+' · 第'+cn[sidx]+'季 · '+ss['title'],1,bg)
        band('分集提案   /   '+lines[tag],ac)
        T(L,86,'第'+cn[sidx]+'季',12,'bold',ac,k=.5)
        T(107,86,ages[sidx],11.15,'text',sub)
        right(R,86,f'第 {sidx*9+1:02d} 至 {sidx*9+9:02d} 集',10.2,'text',ac)
        T(L,130,ss['title'],30,'song',ink,k=1.6,maxw=342)
        T(L,159,ss['lead'],12.1,'kai',ink,maxw=414)
        if tag==0:bird(470,133,.61,ac)
        elif tag==1:watch(473,137,.65,ac)
        else:leaf(475,141,31,24,ac,.6)
        for j,part in enumerate(ss['chapters']):
            y=203+173*j
            line(L,y-18,R,y-18,ac,.55)
            T(L,y+3,f'{3*sidx+j+1:02}',15.9,'it',ac)
            T(74,y+3,part['name'],14.3,'bold',ac,k=.65)
            for k,(episode,shot) in enumerate(part['episodes']):
                idx=sidx*9+j*3+k+1
                yy=y+41+40*k
                T(L,yy,f'{idx:02}',10.4,'num',gray)
                T(67,yy-5,episode,shrink(episode,94,11.7,'bold'),'bold',ink,maxw=94)
                T(67,yy+9,subjects[i][j*3+k+1],9.05,'text',ac,k=.32,maxw=88)
                T(168,yy,shot,shrink(shot,341,11.3,'text'),'text',ink,maxw=341)
                if k>0:line(66,yy-24,R,yy-24,rule,.38)
        line(L,704,R,704,ac,.6)
        T(L,735,'本季意象',10.75,'bold',ac)
        T(108,735,ss['token'],shrink(ss['token'],163,11.4,'text'),'text',sub,maxw=163)
        cue=ss['cue'];q=cues[cue]
        T(286,735,'配乐建议',10.75,'bold',ac);T(350,735,cue+'    '+q['name'],11.35,'text',ink,maxw=135)
        arrow(492,731,ac);jump(279,716,230,35,soundpage(cue))
        foot(idx=True);end()
    begin(52,'尾页 · 田埂上的风',0,night)
    pic(posters[3],0,0,W,495,(0,523,1024,918))
    T(L,559,'阿照把尺子放下。',22.5,'song',ivory,k=.8)
    T(L,598,'阿衡把手表留在了窗台。',22.5,'song',ivory,k=.8)
    T(L,661,'田埂上的两个孩子，还有一下午的时间。',16.5,'kai',honey)
    leaf(467,632,38,22,'B78F55')
    line(L,747,R,747,lrule)
    T(L,778,'浮生有相',13.4,'bold',ivory,k=1.5)
    T(128,778,'系列创作总纲   /   第一版',10.5,'text',mist)
    right(R,778,'返回目录',10.6,'text',honey)
    jump(419,755,100,46,3);end()
