library(readxl)    # 读取 Excel 文件
library(ggplot2)   # 绘制图形
library(dplyr)     # 数据处理
library(rworldmap) # 世界地图数据

# 2. 读取数据
# Run from the directory containing geographic location.xlsx.
data <- read_excel("geographic location.xlsx")  # 读取你的数据文件

# 查看数据格式，确保正确
head(data)

# 3. 清理数据：统一地理位置列格式
data$Geographic_location <- toupper(data$"geographic location")  # 统一为大写字母

# 查看清理后的数据
head(data)

# 4. 获取世界地图数据
world_map <- map_data("world")

# 5. 将数据与地图数据合并
# 注意：地图数据中的地区名称可能和你数据中的名称有差异，确保名称匹配。
map_data <- world_map %>%
  left_join(data, by = c("region" = "geographic location"))

# 查看合并后的数据
head(map_data)

# 6. 绘制世界地图并根据分离株数量填充颜色
plot <- ggplot(map_data, aes(x = long, y = lat, group = group, fill = number)) +
  geom_polygon(color = "white", linewidth = 0.2) +  # 减小白色边界的宽度 (设置边界线宽度为 0.2)
  scale_fill_gradient(low = "#B5E0E1", high = "#2B7A7B", name = "Number of Isolates", na.value = "gray") +  # 使用对数变换和温和渐变色
  theme_minimal() +  # 使用简洁主题
  labs(title = "Global Distribution of Bacterial Strains") +  # 图表标题
  theme(axis.text = element_blank(), axis.ticks = element_blank()) +  # 去除坐标轴
  coord_fixed(ratio = 1.1)  # 设置地图比例

# 7. 保存为 PDF 格式
ggsave("global_distribution_map.pdf", plot = plot, width = 11, height = 7, units = "in", dpi = 300)  # 保存为PDF，设置宽度、高度和分辨率
