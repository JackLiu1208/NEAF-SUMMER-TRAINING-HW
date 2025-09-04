# 函式庫導入
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import openpyxl as px

# 初始化陣列
images = np.zeros((10, 64, 64, 3), dtype=np.uint8)  # 初始化圖片陣列
gray_images = np.zeros((10, 64, 64), dtype=np.uint8)  # 初始化灰階圖片陣列
max_value = np.zeros(10, dtype=np.uint8)  # 初始化最大值陣列
min_value = np.zeros(10, dtype=np.uint8)  # 初始化最小值陣列
mean_value = np.zeros(10, dtype=np.float32)  # 初始化平均值陣列
std_value = np.zeros(10, dtype=np.float32)  # 初始化標準差陣列

# 生成10張隨機三通道圖片
for i in range(10):
    # 設置隨機種子以確保結果可重現
    np.random.seed(i)
    
    # 生成隨機圖片
    images[i,:,:,:] = np.random.randint(0, 255, size=(64, 64, 3), dtype=np.uint8)
    
    # 將圖片轉換為灰階
    gray_images[i,:,:] = np.mean(images[i,:,:,:], axis=2).astype(np.uint8)
    
    #計算最大值
    max_value[i] = np.max(gray_images)
    
    # 計算最小值
    min_value[i] = np.min(gray_images)
    
    # 計算平均值
    mean_value[i] = np.mean(gray_images)
    
    # 計算標準差
    std_value[i] = np.std(gray_images)
    
    # # 顯示灰階圖片
    # plt.figure(figsize=(6, 6))
    # plt.imshow(gray_images, cmap='gray')
    # plt.title(f"Gray Image {i+1}")
    # plt.axis('off')
    # plt.show()
    
    # # 顯示彩色圖片
    # plt.figure(figsize=(6, 6))
    # plt.imshow(images)
    # plt.title(f"Color Image {i+1}")
    # plt.axis('off')
    # plt.show()

# 以subplots顯示所有圖片
fig, axs = plt.subplots(2, 5, figsize=(20, 4))
for i in range(10):
    axs[i // 5, i % 5].imshow(images[i])
    axs[i // 5, i % 5].set_title(f"Image {i+1}")
    axs[i // 5, i % 5].axis('off')
plt.tight_layout()
plt.show()

fig_g, axs_g = plt.subplots(2, 5, figsize=(20, 4))
for i in range(10):
    axs_g[i // 5, i % 5].imshow(gray_images[i,:,:], cmap='gray')
    axs_g[i // 5, i % 5].set_title(f"Gray Image {i+1}")
    axs_g[i // 5, i % 5].axis('off')
plt.tight_layout()
plt.show()
# 將結果存入Excel檔案
d= {
    '圖片編號': np.arange(1, 11),
    '最大值': max_value,
    '最小值': min_value,
    '平均值': mean_value,
    '標準差': std_value
}
df = pd.DataFrame(d)
df.to_excel('20250716_classtest.xlsx', index=False)