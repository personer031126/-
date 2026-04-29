
import pytorch

# 检查是否可以使用 PyTorch
print("PyTorch version:", torch.__version__)

# 创建一个张量并检查是否正常
x = torch.rand(3, 3)
print("Random tensor:\n", x)
