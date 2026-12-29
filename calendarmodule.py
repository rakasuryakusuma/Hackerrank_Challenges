import calendar

def cal_day(m,d,y):
    weekday = calendar.weekday(y,m,d)
    ans = calendar.day_name[weekday].upper()
    return ans

m, d , y = list(map(int,input().split()))
ans = cal_day(m,d,y)
print(ans)