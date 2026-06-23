import os
import glob

def replace_in_file(filepath, replacements):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = content
    for old, new in replacements.items():
        new_content = new_content.replace(old, new)
        
    if content != new_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

replacements = {
    # Noms de modèles Python : on remplace 'it.' par 'gestion.'
    "'it.equipement'": "'gestion.equipement'",
    '"it.equipement"': '"gestion.equipement"',
    "'it.affectation'": "'gestion.affectation'",
    '"it.affectation"': '"gestion.affectation"',
    "'it.intervention'": "'gestion.intervention'",
    '"it.intervention"': '"gestion.intervention"',
    "'it.contrat'": "'gestion.contrat'",
    '"it.contrat"': '"gestion.contrat"',
    "'it.alerte'": "'gestion.alerte'",
    '"it.alerte"': '"gestion.alerte"',
    
    # Wizards
    "'it.reaffectation.wizard'": "'gestion.reaffectation.wizard'",
    '"it.reaffectation.wizard"': '"gestion.reaffectation.wizard"',
    "'it.renouvellement.contrat.wizard'": "'gestion.renouvellement.contrat.wizard'",
    '"it.renouvellement.contrat.wizard"': '"gestion.renouvellement.contrat.wizard"',
    "'it.scan.alertes.wizard'": "'gestion.scan.alertes.wizard'",
    '"it.scan.alertes.wizard"': '"gestion.scan.alertes.wizard"',
    "'it.import.csv.wizard'": "'gestion.import.csv.wizard'",
    '"it.import.csv.wizard"': '"gestion.import.csv.wizard"',
    "'it.export.excel.wizard'": "'gestion.export.excel.wizard'",
    '"it.export.excel.wizard"': '"gestion.export.excel.wizard"',

    # Security CSV (without quotes)
    "it.equipement": "gestion.equipement",
    "it.affectation": "gestion.affectation",
    "it.intervention": "gestion.intervention",
    "it.contrat": "gestion.contrat",
    "it.alerte": "gestion.alerte",
    "it.reaffectation.wizard": "gestion.reaffectation.wizard",
    "it.renouvellement.contrat.wizard": "gestion.renouvellement.contrat.wizard",
    "it.scan.alertes.wizard": "gestion.scan.alertes.wizard",
    "it.import.csv.wizard": "gestion.import.csv.wizard",
    "it.export.excel.wizard": "gestion.export.excel.wizard",
    
    # Textes UI
    "IT Parc": "Gestion Parc",
    "TECHPARK CI": "IT Solutions",
    "https://www.techpark.ci": "https://www.itsolutions-example.com",
    
    "Équipements": "Matériels",
    "Équipement": "Matériel",
    "equipement": "materiel",
    "Equipement": "Materiel",
    
    "Affectations": "Attributions",
    "Affectation": "Attribution",
    "affectation": "attribution",
    
    "Contrats": "Accords",
    "Contrat": "Accord",
    "contrat": "accord",
    
    "Alertes": "Notifications",
    "Alerte": "Notification",
    
    "Interventions": "Maintenances",
    "Intervention": "Maintenance",
    
    # ID Prefixes (Optional but makes it look different)
    "view_it_equipement": "view_gestion_equipement",
    "view_it_affectation": "view_gestion_affectation",
    "view_it_intervention": "view_gestion_intervention",
    "view_it_contrat": "view_gestion_contrat",
    "view_it_alerte": "view_gestion_alerte",
    
    "action_it_equipement": "action_gestion_equipement",
    "action_it_affectation": "action_gestion_affectation",
    "action_it_intervention": "action_gestion_intervention",
    "action_it_contrat": "action_gestion_contrat",
    "action_it_alerte": "action_gestion_alerte",
}

def main():
    base_dir = r"D:\Marc-aurel\it_parc"
    extensions = ["*.py", "*.xml", "*.csv", "*.js"]
    
    files_to_process = []
    for ext in extensions:
        files_to_process.extend(glob.glob(os.path.join(base_dir, "**", ext), recursive=True))
        
    for filepath in files_to_process:
        if "rename.py" in filepath or "__pycache__" in filepath:
            continue
        replace_in_file(filepath, replacements)
        
if __name__ == "__main__":
    main()
