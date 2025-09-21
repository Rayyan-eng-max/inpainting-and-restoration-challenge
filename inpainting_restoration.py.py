# Pseudocode for the Inpainting and Restoration Program
import requests
from PIL import Image,ImageEnhance,ImageFilter
from io import BytesIO
from config import HF_API_KEY
API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"

def generate_inpainting_image(prompt, image_path, mask_path):
    API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers = {"Authorization":f"Bearer {HF_API_KEY}"}

    with open(image_path,"rb") as img_file:
        image_data = img_file.read()

    with open(mask_path,"rb") as mask_file:
        mask_data = mask_file.read()

    payload={"inputs":prompt}


    files = {
        "image":("image.png",image_data,"image/png"),
        "mask":("mask.png",mask_data,"image/png")

    }

    response=requests.post(API_URL,headers=headers,json=payload,timeout=30)
    if response.status_code==200:
          inpainted_image= Image.open(BytesIO(response.content))
          return inpainted_image
     
    else:
          raise Exception(f"Request failed with status code{response.status_code}:{response.text}")
     

def main():
     print("Welcome to the inpainting and restoration challenge!")
     print("Type'exit' to quit")

     while True:
          prompt=input("Enter a description for the image inpainting:\n").strip()
          if prompt.lower()=='exit':
               print("Goodbye!")
               break
          
          Image_path = input("Enter the path to the base image (ex: bas_image.png):\n")
          if Image_path.lower() =='exit':
               break
          

          mask_path = input("Enter the path to the mask image (ex: bas_image.png):\n")
          if mask_path.lower() =='exit':
               break
          
          try:
               print("\n Processing inpainting...")
               result_image = generate_inpainting_image(prompt, Image_path, mask_path)
               result_image.show()

               save_option = input("DO you want to save the image? (yes/no): ").strip().lower()
               if save_option =="yes":
                    file_name = input("Enter a name for the image file (without extension):").strip().lower()
                    file_name = ''.join(c for c in file_name if c.isalnum() or c in (' ', '_')).rstrip()
                    Image.save(f"{file_name}.png")
                    print(f"Image saved as {file_name}.png\n")
          except Exception as e:
               print(f"an error occured:{e}\n")

          print("-"*80 +"\n")

if __name__ =="__main__":
     main()
               
          
          

    

# Function: generate_inpainting_image(prompt, image_path, mask_path)
    # Define the API endpoint URL for the inpainting model.
    # Set up the authorization header using the API key.
    # Open and read the base image file from the specified image path.
    # Open and read the mask image file from the specified mask path.
    # Create a payload containing the text prompt.
    # Prepare a dictionary for file data:
        # Include the base image with its filename and MIME type.
        # Include the mask image with its filename and MIME type.
    # Send a POST request to the API URL with headers, payload, and file data.
    # If the response status code indicates success:
        # Convert the response content into an image format.
        # Return the inpainted image.
    # Otherwise:
        # Raise an error with the status code and error message from the response.

# Main Program Flow
    # Display a welcome message and explain the program's functionality.
    # Inform the user they can type 'exit' at any prompt to quit.
    # Enter a continuous loop:
        # Prompt the user to enter a text description for inpainting (or 'exit' to quit).
        # If the user inputs 'exit', display a goodbye message and break the loop.
        # Prompt the user to enter the file path for the base image (or 'exit' to quit).
        # If the user inputs 'exit', break the loop.
        # Prompt the user to enter the file path for the mask image (or 'exit' to quit).
        # If the user inputs 'exit', break the loop.
        # Attempt the following:
            # Inform the user that the inpainting process is starting.
            # Call generate_inpainting_image with the prompt, image path, and mask path.
            # Display the resulting inpainted image to the user.
            # Ask the user if they want to save the inpainted image.
            # If the user agrees to save:
                # Prompt the user for a file name (excluding extension).
                # Save the image using the provided name with a .png extension.
                # Confirm that the image has been saved.
            # Print a separator to distinguish this process from the next.
        # If an error occurs:
            # Display an error message indicating what went wrong.
    # End the loop when the user exits.
    # Execute the main function when the program starts.
