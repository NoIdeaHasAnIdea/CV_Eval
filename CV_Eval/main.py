import os
from util import read_text, save_json, generate_prompt, call_gemini

def process_cv(jd_text, cv_text, cv_number):
    prompt = generate_prompt(jd_text, cv_text)
    response = call_gemini(prompt)
    output_json_path = f"outputs/cv{cv_number}.json"
    save_json(response, output_json_path)
    return response

def generate_report(json_data):
    score = json_data.get("match_score", 0)
    summary = json_data.get("summary", "")
    strengths = json_data.get("strengths", [])
    missing = json_data.get("missing_requirements", [])
    verdict = json_data.get("verdict", "")

    report = f"""# Atbilstības pārskats

**Punktu skaits:** {score}/100

**Īss apraksts:** {summary}

**Galvenās prasmes un pieredze:**  
{"; ".join(strengths)}

**Trūkstošās prasības:**  
{"; ".join(missing)}

**Verdikts:** {verdict}
"""
    return report

def main():
    os.makedirs("outputs", exist_ok=True)

    # Ielasiet darba aprakstu
    jd_text = read_text("sample_inputs/jd.txt")
    
    # Apstrādājiet katru CV
    for i in range(1, 4):
        cv_path = f"sample_inputs/cv{i}.txt"
        cv_text = read_text(cv_path)
        print(f"Procesēju CV {i}...")
        json_response = process_cv(jd_text, cv_text, i)
        
        # Izveido pārskatu
        report = generate_report(json_response)
        report_path = f"outputs/cv{i}_report.md"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"Pārskats saglabāts {report_path}")

if __name__ == "__main__":
    main()