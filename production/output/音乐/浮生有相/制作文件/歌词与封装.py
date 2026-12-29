import os
from pathlib import Path
import json,subprocess
from base64 import b64encode
W=Path(__file__).resolve().parent
T=W.parent
poster=T.parents[2]/'电影海报_首轮'/'01-浮生有相.png'
ff=os.environ.get("FFMPEG","ffmpeg")
stem='浮生有相-总主题曲·纯音乐版'
wav=T/(stem+'.wav')
mp3=T/(stem+'.mp3')
entries=[[0,"","序曲","河面"],[8.46,"阿照","娘在灯下裁衣裳","纸样"],[13.6,"阿照","我在纸样上画翅膀"],[19.8,"阿照","剪刀沿着春天走了一趟"],[25.6,"阿照","一只燕子，分在两只袖上"],[33,"阿衡","爹把旧表扣在我腕上","旧表"],[38.8,"阿衡","我偷偷拨快了十年时光"],[44.1,"阿衡","木马还没摇出那道门槛"],[50.05,"阿衡","我已坐在爹坐的地方"],[56.3,"合","谁在河那头，喊我的小名","小名"],[62.05,"合","岸上风太大，我没听清"],[68.15,"合","水里两个赤脚的孩子"],[73.35,"合","一个回头，一个答应"],[80.1,"","间奏","过桥"],[88.1,"阿照","后来轮到我裁衣裳","新衣"],[93.08,"阿照","小小的人，站在凳子上"],[100,"阿照","我把剪刀往旁边让了让"],[105.45,"阿照","一整只燕子，歇在她肩上"],[112.05,"阿衡","新桥通车的那一年","渡口"],[117.9,"阿衡","野草悄悄长过了船舷"],[123.7,"阿衡","爹问，几点了？我低头看"],[129.45,"阿衡","一轮落日，刚好盛满表盘"],[135.9,"合","谁在河那头，喊我的小名","隔水"],[142.18,"合","隔了这么多年，还那么轻"],[147.83,"合","水里两个赤脚的孩子"],[153.36,"合","一个回头，一个答应"],[160,"","间奏","回声"],[168.02,"阿照","我把两只衣袖轻轻一拢","两袖"],[172.12,"阿照","燕子就合上了翅膀"],[176.15,"阿衡","我把旧表贴在耳旁"],[180.13,"阿衡","听见木马跨过了门槛"],[184.04,"合","谁在河那头，喊我的小名","白头"],[190.1,"合","这一回，风很轻，水很静"],[196.05,"合","岸上两个白头的人"],[202.08,"合","一个回头，一个答应"],[210.75,"","间奏","倒影"],[216.08,"阿照","你把木马放在岸上","小时候"],[219.91,"阿衡","你把纸鸟放进风里"],[223.95,"合","我们一低头"],[226.02,"合","水里还住着小时候"],[231.7,"","尾声","河岸风声"]]
def fmt(s):return f'{int(s)//60:02d}:{s%60:05.2f}'
def write_song():
    txt=['浮生有相','系列总主题曲  ·  双人歌词','','阿照　女声　　阿衡　男声　　合　双声部','']
    lrc=['[ti:浮生有相]','[al:浮生有相 · 系列总主题曲]','[length:04:00.00]','[offset:0]']
    role=''
    for row in entries:
        sec,who,line=row[:3]
        t=fmt(sec)
        if who:
            if (len(row)>3 or who!=role):
                if txt[-1]:txt.append('')
                txt.append('〔'+who+'〕')
            txt.append(line)
            lrc.append('['+t+']'+who+'　'+line)
        else:lrc.append('['+t+']')
        role=who
    lyrics='\n'.join(txt)+'\n'
    (T/'浮生有相-完整双人歌词.txt').write_text(lyrics,encoding='utf-8-sig')
    (T/(stem+'.lrc')).write_text('\n'.join(lrc)+'\n',encoding='utf-8-sig')
    if not mp3.exists():
        subprocess.run([ff,'-n','-nostdin','-loglevel','error','-i',str(wav),'-i',str(poster),'-map','0:a:0','-map','1:v:0','-c:a','libmp3lame','-q:a','2','-c:v','copy','-disposition:v:0','attached_pic','-id3v2_version','3','-metadata','title=浮生有相（纯音乐版）','-metadata','artist=浮生有相','-metadata','album=浮生有相 · 系列原声','-metadata','genre=Soundtrack','-metadata','track=1','-metadata','lyrics='+lyrics,'-metadata:s:v','title=浮生有相','-metadata:s:v','comment=Cover (front)',str(mp3)],check=True)
    page=W/'试听页模板.html'
    if page.exists():
        content=page.read_text('utf8').replace('%%ROWS%%',json.dumps(entries,ensure_ascii=False)).replace('%%POSTER%%',b64encode(poster.read_bytes()).decode()).replace('%%MP3%%',b64encode(mp3.read_bytes()).decode())
        (T/'浮生有相-同步歌词试听.html').write_text(content,encoding='utf8')
if __name__=='__main__':write_song()
