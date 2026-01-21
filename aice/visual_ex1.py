import matplotlib.pyplot as plt 

plt.figure(figsize=(10,4))
plt.plot([1,2,3],[100,120,110], label='Month Profit') # x, y
plt.plot([1,2,3],[160,90,1], label='Minus Month Profit') # x, y
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.title('Title')
plt.show()


y = [5, 3, 7, 10, 9, 5, 3.5, 8]
x = list(range(len(y)))

plt.figure(figsize=(12,4))
plt.bar(x, height=y)
plt.show()

# 한글폰트 사용하기
import matplotlib.font_manager as fm
plt.rc('font', family='D2Coding')
plt.rc('axes', unicode_minus=False)

x = list(range(0,10))
y1 = list(range(0,10))
y2 = list(range(0,20,2))
y3 = list(range(0,40,4))

plt.figure(figsize=(12,4))
plt.plot(x,y1, 'r^-')
plt.plot(x,y2, 'bs:')
plt.plot(x,y3, 'y')
plt.show()


plt.figure(figsize=(15,5))
plt.subplot(131)
plt.plot([1,2,3],[110,130,120])

plt.subplot(132)
plt.plot(['M','T','W','T','F','S','S'],[28,30,29,31,32,31,31])
plt.xlabel('Day')
plt.ylabel('Temp')
plt.title('High Temperature')

plt.subplot(133)
y = [5,3,7,10,9,5,3.5,8]
x= range(len(y))
plt.bar(x,height=y)

plt.show()
