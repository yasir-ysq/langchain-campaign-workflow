import torch
import torch.nn as nn
import torch.optim as optim

# Check if PyTorch is using the GPU
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
print("Using device:", device)


# Simple model
class SimpleModel(nn.Module):
    def __init__(self):
        super(SimpleModel, self).__init__()
        self.fc1 = nn.Linear(784, 128)
        self.fc2 = nn.Linear(128, 10)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = self.fc2(x)
        return x


model = SimpleModel().to(device)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Dummy data
x_train = torch.randn(60000, 784).to(device)
y_train = torch.randint(0, 10, (60000,)).to(device)

# Train the model
for epoch in range(5):
    optimizer.zero_grad()
    outputs = model(x_train)
    loss = criterion(outputs, y_train)
    loss.backward()
    optimizer.step()
    print(f"Epoch [{epoch+1}/5], Loss: {loss.item():.4f}")
