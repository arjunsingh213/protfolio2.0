from PIL import Image

def remove_background(input_path, output_path):
    img = Image.open(input_path).convert("RGBA")
    datas = img.getdata()

    newData = []
    for item in datas:
        # If the pixel is close to white, make it transparent
        # 240 is a safe threshold for "near white"
        if item[0] > 240 and item[1] > 240 and item[2] > 240:
            newData.append((255, 255, 255, 0))
        else:
            newData.append(item)

    img.putdata(newData)
    img.save(output_path, "PNG")

input_img = r"C:\Users\DELL\.gemini\antigravity\brain\df86b632-d481-4fb9-9527-2cb897d9a620\arjun_hero_banner_with_splash_v2_1770296102270.png"
output_img = r"c:\Users\DELL\Downloads\jack-portfolio-master\assets\images\arjun_transparent.png"
remove_background(input_img, output_img)
print("Background removed successfully.")
