import pandas as pd
'''
df=pd.read_csv("gradedata.csv")
# print(df.to_string()) #gradedata.csv la string
#ví dụ: tạo dữ liệu với pandas
mydata = {
    'car':['oto1', 'oto2', 'oto3', 'oto4', 'oto5', 'oto6'],
    'passings':[3,7,1,5,8,2],
    'failings':[3,7,1,5,8,2],
}
myvar=pd.DataFrame(mydata)
print(myvar)
# Checking Pandas Version (Kiểm tra phiên bản Pandas)
print(pd.__version__)
#series
a =[1,7,2]
seri=pd.Series(a)
print(seri) #dtype: int64 là kiểu dữ liệu int 64 -bit
#tạo label(index) tuỳ ý
a = [1,7,3]
seri=pd.Series(a, index=['x','y','z'])
print(seri)
#TRUY Cập bằng label
print(seri['y']) #7
#tạo seri bằng dictionary
calo={
    'day1': 420,
    "day2": 512,
    'day3': 555,
}
myvar=pd.Series(calo)
print(myvar)
#locate row: lấy dòng row bằng loc
#loc: lấy 1 hoặc nhiều dòng theo index
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

df = pd.DataFrame(data)
print(df)
print(df.loc[0]) #kết qủa trả về series(vì chỉ có 1 dòng)
print(df.loc[[0,1]]) #[[]] --> dataframe
df = pd.DataFrame(
  data,
  index=["day1", "day2", "day3"]
)

print(df)
#đọc file csv
df=pd.read_csv("gradedata.csv")
# print(df.to_string()) #in toàn bộ
#in một phần
print (df) #mặc định 5 dòng đầu, 5 dòng cuối --> tránh nặng quá
#kiểm tra số dòng tối đa được hiển thị
print(pd.options.display.max_rows) #60 -> nếu dataframe trên 60 thì không in toàn bộ
#tăng so dòng hiển thị khi cần: pd.options.display.max_rows = 9999
print(df.head()) #in 5 dòng đầu
print(df.tail()) # in 5 dòng cuối
data = {
  "Duration": {
    "0": 60,
    "1": 60,
    "2": 60,
    "3": 45,
    "4": 45,
    "5": 60
  },
  "Pulse": {
    "0": 110,
    "1": 117,
    "2": 103,
    "3": 109,
    "4": 117,
    "5": 102
  },
  "Maxpulse": {
    "0": 130,
    "1": 145,
    "2": 135,
    "3": 175,
    "4": 148,
    "5": 127
  },
  "Calories": {
    "0": 409,
    "1": 479,
    "2": 340,
    "3": 282,
    "4": 406,
    "5": 300
  }
}

df = pd.DataFrame(data)
print(df)
print(df.info()) #xem thông tin tổng quát
'''
#xem nhanh du lieu
df=pd.read_csv("gradedata.csv")
df.head() #5 dòng đầu tiên
print(df.head())
print(df.head(10)) #10 dòng
#tail - 5 dòng cuối
#Cleaning data
'''
1. Không có dữ liệu (Null) --> xoá cả dòng
- tạo dataframe mới: new_df = df.dropna()
- xoá trực tiếp trong dataframe df.dropna(inplace=True)
--> thay giá trị ô trống 
- Thay tất cả ô trống bằng 1 so: df.fillna(130, inplace=True)
- Thay cho 1 ô cụ the: df.fillna({"Calories": 130}, inplace=True)
--> Thay MEAN/ MEDIAN/MODE 
- lấy TB cột --> điền vào chỗ trống: 
x = df["Calories"].mean()
df.fillna({"Calories": x}, inplace=True)
- lấy MEDIAN - giá tri ở giữa
x = df["Calories"].median()
df.fillna({"Calories": x}, inplace=True)
- MODE: giá trị xuất hiện nhiều nhất 
x = df["Calories"].mode()[0]
df.fillna({"Calories": x}, inplace=True)
2. Sai định dạng (Ngày tháng nhưng để là text)
- df['Date'] = pd.to_datetime(df['Date'], format='mixed')
- xoá dòng: df.dropna(subset=['Date'], inplace=True)
3. Dữ liệu sai logic 
- Sửa trực tiep dữ liệu sai: df.loc[7, 'Duration'] = 45
- đặt luật/ giới hạn giá trị 
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.loc[x, "Duration"] = 120
- xoá dòng có dữ liệu sai: 
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.drop(x, inplace=True)
4. Lặp dữ liệu
- dùng pandas để phát hiện lặp: print(df.duplicated())
- xoa trùng: df.drop_duplicates(inplace=True)
- kiểm tra sau khi xoá: print(df.duplicated())

'''
print(df.corr(numeric_only=True)) #chi lam vc với số
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("gradedata.csv")
df.plot()
plt.show()

import pandas as pd

gradedata = {
    "Math": [8, 6, 9, 4, 7, 10, 5],
    "English": [7, 8, 6, 5, 9, 9, 6],
    "Physics": [6, 7, 8, 4, 6, 9, 5]
}

import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame(gradedata)

print(df.corr())

df.plot(kind="scatter", x="Math", y="Physics") #mối liên ẹe giũa 3 mon
plt.show()

df["Math"].plot(kind="hist") #phân bố điểm cao nhất
plt.show()

df["Math"].plot(kind="box") #phat hien diem bat thuong
plt.show()


