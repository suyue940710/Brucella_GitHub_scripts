# Run from the directory containing Brucella_fastANI.xlsx.

# 加载必要的包
library(readxl)
library(tidyr)
library(dplyr)

# 读取Excel文件（假设文件名为Brucella_fastANI.xlsx）
data <- read_excel("Brucella_fastANI.xlsx")

# 确保genome和ref列为字符类型
data <- data %>% mutate(across(c(genome, ref), as.character))

# 转换为宽格式矩阵（自动处理重复项，默认取唯一值）
wide_data <- data %>%
  pivot_wider(
    names_from = ref,
    values_from = identity,
    values_fill = NA  # 缺失值填充为NA
  )

# 输出结果（可保存为CSV或Excel）
write.csv(wide_data, "Brucella_fastANI_matrix.csv", row.names = FALSE)
