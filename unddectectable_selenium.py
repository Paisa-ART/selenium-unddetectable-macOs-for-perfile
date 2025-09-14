import os
import shutil
import undetected_chromedriver as uc

ORIGINAL_PROFILE = "/Users/YourPerfile/Library/Application Support/Google/Chrome/Profile 9"
AUTOMATION_PROFILE = "/Users/Yourperfile/.chrome_automation_profile/Profile 9"#choose your perfile 

if not os.path.exists(AUTOMATION_PROFILE):
    os.makedirs(os.path.dirname(AUTOMATION_PROFILE), exist_ok=True)
    shutil.copytree(ORIGINAL_PROFILE, AUTOMATION_PROFILE)
    print("Perfil clonado para automatización.")
else:
    print("clonado Perfectamente")

options = uc.ChromeOptions()
options.add_argument(f"--user-data-dir=/Users/You perfile/.chrome_automation_profile")
options.add_argument("--profile-directory=Profile 9")
options.add_argument("--start-maximized")

driver = uc.Chrome(version_main=140, options=options)
driver.get("https://www.google.com")
