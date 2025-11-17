import torch
import torchvision.transforms as transforms
from PIL import Image
from transformers import AutoTokenizer, AutoModelForCausalLM

# Check for CUDA availability
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Load pre-trained image captioning model and tokenizer
model_name = "Salesforce/blip-image-captioning-large" # Or another suitable model
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name).to(device)

# Image transformation pipeline
transform = transforms.Compose([
    transforms.Resize((384, 384)),  # Standard size for many models
    transforms.ToTensor(),
    transforms.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225)) # ImageNet normalization
])

# Synthetic image data (replace with actual image loading)
# Creating a dummy image using PIL
def create_dummy_image(width=384, height=384, color=(128, 128, 128)):
    """Creates a dummy image with specified dimensions and color."""
    img = Image.new('RGB', (width, height), color)
    return img

# Create a dummy image
dummy_image = create_dummy_image()

# Function to generate caption
def generate_caption(image):
    """Generates a caption for a given image."""
    image = transform(image).unsqueeze(0).to(device) # Add batch dimension
    with torch.no_grad():
        output = model.generate(inputs=image, max_length=50, num_return_sequences=1) # Adjusted parameters
    caption = tokenizer.decode(output[0], skip_special_tokens=True)
    return caption

# Generate caption for the dummy image
caption = generate_caption(dummy_image)
print("Generated Caption:", caption)

# Example of generating a caption from a real image (commented out to avoid file dependencies)
# image_path = "path/to/your/image.jpg"
# try:
#     real_image = Image.open(image_path).convert("RGB") # Ensure RGB format
#     real_caption = generate_caption(real_image)
#     print("Generated Caption for Real Image:", real_caption)
# except FileNotFoundError:
#     print(f"Error: Image file not found at {image_path}")
# except Exception as e:
#     print(f"Error processing real image: {e}")