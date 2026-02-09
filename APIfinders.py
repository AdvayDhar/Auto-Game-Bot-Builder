import google.generativeai as genai
import os
import time

genai.configure(api_key="")

TEST_PROMPT = "Say OK."

def probe_models():
    print("Probing Gemini models...\n")

    for model in genai.list_models():
        name = model.name
        methods = model.supported_generation_methods

        print(f"Model: {name}")

        if "generateContent" not in methods:
            print("  ❌ generateContent not supported")
            print("-" * 60)
            continue

        try:
            m = genai.GenerativeModel(name)
            response = m.generate_content(
                TEST_PROMPT,
                generation_config={"max_output_tokens": 5},
            )

            print("  ✅ generateContent works")
            print(f"  Response: {response.text.strip()}")

        except Exception as e:
            err = str(e)

            if "RESOURCE_EXHAUSTED" in err:
                print("  ⚠️ Quota exhausted (RPM / TPM hit)")
            elif "PERMISSION_DENIED" in err:
                print("  ❌ Permission denied")
            elif "INVALID_ARGUMENT" in err:
                print("  ❌ Invalid argument / config")
            else:
                print("  ❌ Error:", err[:200])

        print("-" * 60)
        time.sleep(0.5)  # avoid accidental rate limiting

if __name__ == "__main__":
    probe_models()
