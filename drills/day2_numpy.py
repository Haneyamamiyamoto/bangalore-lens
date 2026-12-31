import numpy as np

a = np.array([[1,2,3],[4,5,6]])
print(a.shape)
print(a[0])
print(a[:,0])
print(a.sum(axis=0))
print(a.sum(axis=1))


print(a-a.mean(axis=0))
print(a-a.mean(axis=1, keepdims=True))
# print(a-a.mean(axis=1))

img = np.arange(24).reshape(2, 4, 3)   # 2 high, 4 wide, 3 colours
print(img[:, :, 0].shape)
print(img.mean(axis=2).shape)

print((img-img.mean(axis =(0,1), keepdims = True)).shape)

b= np.array([[10,20],[30,40]])

print(b-b.mean(axis=0))
print(b-b.mean(axis=1, keepdims=True))