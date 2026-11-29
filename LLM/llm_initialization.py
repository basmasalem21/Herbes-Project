# LLM/llm_initialization.py

import os

from config import (
    LLM_MODEL,
    GEMINI_API_KEY,
    GROQ_API_KEY,
    QWEN_API_KEY,
)

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

from openai import OpenAI


# =========================================================
# 1. Cloud Model Configuration
# =========================================================

# حطي اسم موديل Groq المتاح عندك في config.py
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# Qwen model
QWEN_MODEL = os.getenv("QWEN_MODEL", "qwen3.8-max")

# Qwen endpoint
QWEN_BASE_URL = (
    "https://ap-southeast-1.maas.qwencloudapi.com/"
    "compatible-mode/v1"
)


# =========================================================
# 2. Create Prompt
# =========================================================

def create_prompt(query, context):

    return f"""
أنت مساعد ذكي للبحث في كتاب طب الأعشاب.

أجب عن سؤال المستخدم اعتمادًا على السياق الموجود فقط.

إذا لم تجد الإجابة في السياق، قل إن المعلومة غير موجودة
في الجزء المسترجع من الكتاب.

لا تضف معلومات من خارج السياق.

السياق:
{context}

سؤال المستخدم:
{query}

الإجابة:
"""


# =========================================================
# 3. Helper: Extract Text
# =========================================================

def extract_text(response):

    content = response.content

    # لو الرد نص عادي
    if isinstance(content, str):
        return content

    # لو الرد عبارة عن list of content blocks
    if isinstance(content, list):

        text_parts = []

        for part in content:

            if isinstance(part, dict):

                text_value = part.get("text")

                if text_value:
                    text_parts.append(text_value)

            elif hasattr(part, "text"):

                text_parts.append(part.text)

        return "\n".join(text_parts)

    return str(content)


# =========================================================
# 4. Gemini
# =========================================================

def call_gemini(prompt):

      if not GEMINI_API_KEY:
          raise ValueError("Gemini API key is missing.")

      model = ChatGoogleGenerativeAI(
          model="gemini-2.5-flash",
          google_api_key=GEMINI_API_KEY,
          temperature=0.2,
          max_retries=0,
      )

      response = model.invoke(prompt)

      return extract_text(response)


# =========================================================
# 5. Groq
# =========================================================

def call_groq(prompt):

    if not GROQ_API_KEY:
        raise ValueError("Groq API key is missing.")

    if not GROQ_MODEL:
        raise ValueError(
            "GROQ_MODEL is missing. Add your available Groq model "
            "name to config.py or environment variables."
        )

    model = ChatGroq(
        model=GROQ_MODEL,
        groq_api_key=GROQ_API_KEY,
        temperature=0.2,
        max_retries=0,
    )

    response = model.invoke(prompt)

    return extract_text(response)


# =========================================================
# 6. Qwen
# =========================================================

def call_qwen(prompt):

    if not QWEN_API_KEY:
        raise ValueError("Qwen API key is missing.")

    client = OpenAI(
        api_key=QWEN_API_KEY,
        base_url=QWEN_BASE_URL,
        timeout=45,
        max_retries=0,
    )

    response = client.responses.create(
        model=QWEN_MODEL,
        input=prompt,
        extra_body={
            "enable_thinking": True
        },
    )

    # استخدمي الإجابة النهائية فقط
    if hasattr(response, "output_text") and response.output_text:
        return response.output_text

    # Fallback لو output_text مش موجود
    answer_parts = []

    for item in response.output:

        if item.type == "message":

            for content_item in item.content:

                if hasattr(content_item, "text"):
                    answer_parts.append(content_item.text)

    if answer_parts:
        return "\n".join(answer_parts)

    raise RuntimeError("Qwen returned an empty response.")


# =========================================================
# 7. Cloud Fallback
# =========================================================
def generate_cloud(query, context):

    prompt = create_prompt(query, context)

    providers = [
        ("Gemini", call_gemini),
        ("Groq", call_groq),
        ("Qwen", call_qwen),
    ]

    errors = []

    for provider_name, provider_function in providers:

        try:
            print(f"Trying {provider_name}...")

            answer = provider_function(prompt)

            if not answer or not answer.strip():
                raise RuntimeError("Provider returned an empty answer.")

            print(f"LLM used: {provider_name}")

            return answer, provider_name

        except Exception as e:
            print(f"{provider_name} failed: {e}")
            errors.append(f"{provider_name}: {e}")

    raise RuntimeError(
        "All cloud providers failed:\n" + "\n".join(errors)
    )
# =========================================================
# 8. Local Model - Lazy Loading
# =========================================================

_local_tokenizer = None
_local_model = None


def load_local_model():

    global _local_tokenizer
    global _local_model

    # لو اتحمل قبل كده، مش هنحمّله تاني
    if _local_model is not None:
        return _local_tokenizer, _local_model

    print("Loading local Hugging Face model...")

    from transformers import (
        AutoTokenizer,
        AutoModelForCausalLM,
    )

    _local_tokenizer = AutoTokenizer.from_pretrained(
        LLM_MODEL
    )

    _local_model = AutoModelForCausalLM.from_pretrained(
        LLM_MODEL,
        device_map="auto",
    )

    print("Local model loaded successfully.")

    return _local_tokenizer, _local_model


# =========================================================
# 9. Generate with Local Model
# =========================================================

def generate_local(query, context):

    tokenizer, model = load_local_model()

    messages = [
        {
            "role": "system",
            "content": """
أنت مساعد ذكي للبحث في كتاب طب الأعشاب.
أجب اعتمادًا على السياق فقط.
إذا لم تجد الإجابة في السياق، وضّح ذلك.
"""
        },
        {
            "role": "user",
            "content": f"""
السياق:
{context}

السؤال:
{query}
"""
        }
    ]

    inputs = tokenizer.apply_chat_template(
        messages,
        add_generation_prompt=True,
        tokenize=True,
        return_dict=True,
        return_tensors="pt",
    ).to(model.device)

    outputs = model.generate(
        **inputs,
        max_new_tokens=256,
        do_sample=False,
    )

    input_length = inputs["input_ids"].shape[-1]

    generated_tokens = outputs[0][input_length:]

    answer = tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True,
    )

    return answer.strip()