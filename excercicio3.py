import torch

tensor_img = torch.rand(64, 64)
print(tensor_img.shape)

tensor_canais = tensor_img.unsqueeze(0)
print(tensor_canais.shape)

tensor_batch = tensor_canais.unsqueeze(0)
print(tensor_batch.shape)

tensor_original = tensor_batch.squeeze()
print(tensor_original.shape)