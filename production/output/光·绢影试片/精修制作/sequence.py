baseStory=drawfilm
def drawfilm(t):
 if t<5.5:carriage(t)
 elif 26<=t<34.5:front(t)
 elif 15.5<=t<21:spill(t)
 elif 11<=t<15.5:cradle(t)
 elif 43.93<=t<46.5:childClose(t)
 elif 5.5<=t<8.48:quietStage(t)
 elif 8.48<=t<11:benches(t)
 elif 38<=t<43.93:childDoor(t)
 elif 21<=t<26:askance(t)
 elif t>=46.5:finale(t)
 else:baseStory(t)
