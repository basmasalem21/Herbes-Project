#************************************Importing Libraries********************************************************
from transformers import AutoProcessor, AutoModelForMultimodalLM
import re
import torch
from PIL import Image
from pathlib import Path
import gc
import json
import os
from config import IMAGES_DIR , OCR_EXTRACTED_DATA_PATH ,OCR_MODEL
#**********************************Function of loading model**********************************************************


def load_ocr_model(model_name):
  processor = AutoProcessor.from_pretrained(model_name)
  model = AutoModelForMultimodalLM.from_pretrained(model_name, device_map="auto")
  print(f"successfully loaded processor and model of {model_name}") 
  return processor, model
  

#***************************Clean OCR Output*****************************************************************
def clean_ocr_output(text):

    # Remove reasoning tags
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)

    lines = text.splitlines()
    cleaned = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # Remove numbered explanations
        if re.match(r"^\d+[\.\-]", line):
            continue

        # Remove bullet points
        if line.startswith(("-", "*", "•")):
            continue

        # Ignore lines containing explanatory phrases
        forbidden = [
            "تحليل الطلب",
            "معالجة الصورة",
            "ترتيب النص",
            "تنفيذ القواعد",
            "النتيجة النهائية",
            "المستخدم يطلب",
            "العنوان الرئيسي",
            "العنوان الفرعي",
            "اسم المؤلف",
            "الاسم الكامل",
            "الحفاظ على",
            "التأكد من",
        ]

        if any(word in line for word in forbidden):
            continue

        if re.search(r"[\u0600-\u06FF]", line):
            cleaned.append(line)

    return "\n".join(cleaned)





#********************************************************************************************

def ocr(image_folder_path,output_file_path,processor,model):


  image_folder = Path(image_folder_path)

  model.eval()

  image_paths = sorted(
      [
          p for p in image_folder.iterdir()
          if p.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
      ],
      key=lambda p: int(p.stem.split("_")[-1])
  )

  # Load already processed pages
  processed = set()

  if os.path.exists(output_file_path):
      with open(output_file_path, "r", encoding="utf-8") as f:
          for line in f:
              data = json.loads(line)
              processed.add(data["page"])

  print(f"Already processed: {len(processed)}")
  print(f"Total images: {len(image_paths)}")
  i=0
  for i, image_path in enumerate(image_paths, start=1):
      if i not in range(19,239):
        continue
      # Skip completed pages
      if i in processed:
        continue
      

      try:

          image = Image.open(image_path).convert("RGB")
          image.thumbnail((1024, 1024))

          messages = [
              {
                  "role": "user",
                  "content": [
                      {"type": "image", "image": image},
                      {
                          "type": "text",
                          "text": """
          أنت نظام OCR احترافي متخصص في قراءة واستخراج النصوص العربية من الصور والمستندات.

          اقرأ الصورة واستخرج جميع النصوص العربية بدقة عالية.

          حافظ على:
          - النص الأصلي دون إعادة صياغة.
          - الحروف والنقاط والهمزات والتشكيل.
          - ترتيب القراءة من اليمين إلى اليسار.
          - ترتيب الفقرات والأسطر.
          - الأرقام والتواريخ وعلامات الترقيم.

          استخرج النص العربي فقط وتجاهل الإنجليزية.

          إذا تعذر قراءة كلمة استخدم [غير واضح].

          أخرج النص المستخرج فقط دون أي شرح إضافي.
          """
                      }
                  ]
              }
          ]

          inputs = processor.apply_chat_template(
              messages,
              add_generation_prompt=True,
              tokenize=True,
              return_dict=True,
              return_tensors="pt",
              enable_thinking=False
          ).to(model.device)

          with torch.inference_mode():

              outputs = model.generate(
                  **inputs,
                  max_new_tokens=700,
                  do_sample=False,
                  use_cache=True
              )

          extracted_text = processor.decode(
              outputs[0][inputs["input_ids"].shape[-1]:],
              skip_special_tokens=True
          )

          cleaned_extracted_text=clean_ocr_output(extracted_text)

          # Save immediately after each page
          result = {
              "source":"كتاب الأعشاب دواء لكل داء تأليف فيصل بن محمد عراقي",
              "page": i,
              "text": cleaned_extracted_text
          }

          with open(output_file_path, "a", encoding="utf-8") as f:
              f.write(json.dumps(result, ensure_ascii=False) + "\n")
              f.flush()
              os.fsync(f.fileno())

          print(f"Successfully processed page {i}/{len(image_paths)}")

          del inputs, outputs, image

      except Exception as e:

          print(f"Error at page {i}: {image_path.name}")
          print(e)

      finally:
          gc.collect()

          if torch.cuda.is_available():
              torch.cuda.empty_cache()

  print("OCR processing finished!") 







#******************************Trying Functions**************************************************************
#try loading ocr model
processor,model=load_ocr_model(OCR_MODEL)
ocr(IMAGES_DIR,OCR_EXTRACTED_DATA_PATH,processor=processor,model=model)

