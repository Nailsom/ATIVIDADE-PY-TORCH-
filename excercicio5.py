import torch

T1 = torch.rand(2, 2)
T2 = torch.rand(2, 2)

tensor_concat = torch.cat((T1, T2), dim=0)
print(tensor_concat)
print(tensor_concat.shape)

tensor_stacked = torch.stack((T1, T2), dim=0)
print(tensor_stacked)
print(tensor_stacked.shape)