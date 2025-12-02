import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms, models
from torch.utils.data import DataLoader

# -----------------------------
# 1. TRANSFORMS (DATA PREP)
# -----------------------------
transform_train = transforms.Compose([
    transforms.Resize((224, 224)),          # CIFAR10 is 32x32, ResNet expects 224x224
    transforms.RandomHorizontalFlip(),      # simple augmentation
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])  # ImageNet normalization
])

transform_test = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])  # ImageNet normalization
])


# -----------------------------
# 2. LOAD CIFAR-10
# -----------------------------
train_data = datasets.CIFAR10(
    root="data",
    train=True,
    transform=transform_train,
    download=False  # Set to False to avoid network issues
)

test_data = datasets.CIFAR10(
    root="data",
    train=False,
    transform=transform_test,
    download=False  # Set to False to avoid network issues
)

train_loader = DataLoader(train_data, batch_size=32, shuffle=True)
test_loader = DataLoader(test_data, batch_size=32)


# -----------------------------
# 3. LOAD PRETRAINED MODEL
# -----------------------------
model = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)

# Replace the final FC layer for 10 CIFAR classes
num_classes = 10
model.fc = nn.Linear(model.fc.in_features, num_classes)

# Unfreeze the whole model (full fine-tuning)
for param in model.parameters():
    param.requires_grad = True


# -----------------------------
# 4. LOSS + OPTIMIZER
# -----------------------------
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=1e-4)


# -----------------------------
# 5. TRAINING LOOP
# -----------------------------
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = model.to(device)

epochs = 5  # keep small at first

for epoch in range(epochs):
    model.train()
    running_loss = 0

    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)

        optimizer.zero_grad()

        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        running_loss += loss.item()

    print(f"Epoch [{epoch+1}/{epochs}] - Loss: {running_loss/len(train_loader):.4f}")


# -----------------------------
# 6. VALIDATION LOOP
# -----------------------------
model.eval()
correct = 0
total = 0

with torch.no_grad():
    for images, labels in test_loader:
        images, labels = images.to(device), labels.to(device)
        outputs = model(images)

        _, predicted = torch.max(outputs, 1)

        correct += (predicted == labels).sum().item()
        total += labels.size(0)

accuracy = 100 * correct / total
print(f"Validation Accuracy: {accuracy:.2f}%")
