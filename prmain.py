import pickle  #برای ذخیره باینری فایل ها
from collections import deque # برای ذخیره سازی الگو هایی که تولید شده  
import pandas as pd #کار با دیتا بیس به سبک ماشین لرنینگ

def vorodi():
    N=int(input("size puzzle؟"))
    star_num=set(map(int , input().split())) #ورودی گرفتن ارایه ستاره 

    goal_State=list(map(int,input().split()))
    test = list(map(int,input().split()))

    return N , star_num, tuple(goal_State) , tuple(test)


def patter_maker(state,star_num): # با توجه به ورودی و خروجی گرفته شده الگوری اصلی ما را میسازد
    pat=[]
    for val in state:
        if val in star_num:
            pat.append(-1)
        else: 
            pat.append(val)
    
    return tuple(pat)


def blank_fun(goal_State): # جایی که باید خالی بذارد را پیدا میکند
    return goal_State.index(0)

def swap1(state, i, j):
    lst = list(state)
    lst[i], lst[j] = lst[j], lst[i]
    return tuple(lst)


def nex_state(goal_State ,N): #تولید استیت های مختلف از گل استیت ما
    next_s = []
    blank = goal_State.index(0)
    r ,c = divmod(blank,N)

    pos_mov=  [(-1,0),(1,0),(0,-1),(0,1)] #حرکات ممکن 

    for dr, dc in pos_mov:
        nr, nc = r + dr, c + dc
        if 0 <= nr < N and 0 <= nc < N:
            new_blank = nr*N + nc
            next_s.append(swap1(goal_State, blank, new_blank))

    return next_s


def dbfunc(goal_State, star_num,N):
    queue = deque()
    visited = {}

    start_pos = patter_maker(goal_State,star_num)

    queue.append((goal_State,0))
    visited[start_pos]= 0 
    i = 0
    while queue:
        state , cost = queue.popleft()
        
        for next_s in nex_state(state,N):
            pat = patter_maker(next_s,star_num)
            i = i+1
            print(i)
            if pat not in visited: 
                visited[pat] = cost+1 
                queue.append((next_s,cost+1))   

    return visited
def save_on_dataframe(db,filename="pdb.csv"):
    data =[]

    for key, value in db.items():
        row = list(key) +[value]   # داخل یک ستون ماتریس را به فرمت سطری ذخیره میکند (مانند رم ) و به عنوان عنصر N^2+1 مقدار هیورستیک رو داریم
        data.append(row)

    df = pd.DataFrame(data)
    df.to_csv(filename,index=False)

    print("database is:",filename)

def heuristic(state, db, star_num):
    pat = patter_maker(state, star_num)
    return db.get(pat, -1)


def print_state(state, N):
    for i in range(N):
        print(state[i*N:(i+1)*N])
    print()


if __name__ == "__main__":
    N, star_numbers, goal_state, test_state = vorodi()

    print("\n start working on database")
    db = dbfunc(goal_state, star_numbers, N)
    save_on_dataframe(db)
    print("size:", len(db))

    print("\n input your test")
    print_state(test_state, N)

    h = heuristic(test_state, db, star_numbers)

    print("heuristic:", h)