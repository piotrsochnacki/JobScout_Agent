import pandas as pd
from jobspy import scrape_jobs
from config import SEARCH_CRITERIA

def get_global_jobs():
    all_jobs = pd.DataFrame()
    for role in SEARCH_CRITERIA["roles"]:
        # Only search a subset to keep it fast and avoid blocks during testing
        for location in SEARCH_CRITERIA["locations"]:
            try:
                print(f"Scraping JobSpy for {role} in {location}...")
                jobs = scrape_jobs(
                    site_name=["linkedin", "indeed", "glassdoor"],
                    search_term=role,
                    location=location,
                    results_wanted=5,
                    country_eea="Poland" if location != "Remote" else "Worldwide"
                )
                if not jobs.empty:
                    all_jobs = pd.concat([all_jobs, jobs])
            except Exception as e:
                print(f"Error scraping {role} in {location} globally: {e}")
                
    if all_jobs.empty:
        return []

    # Clean and filter
    all_jobs = all_jobs.drop_duplicates(subset=["job_url"])
    
    formatted_jobs = []
    for _, row in all_jobs.iterrows():
        salary_str = ""
        min_amt = row.get('min_amount')
        max_amt = row.get('max_amount')
        currency = row.get('currency', '')
        
        if pd.notna(min_amt) and pd.notna(max_amt):
            salary_str = f"{min_amt} - {max_amt} {currency}".strip()
        elif pd.notna(min_amt):
            salary_str = f"{min_amt} {currency}".strip()
            
        formatted_jobs.append({
            "title": row.get("title", "Unknown"),
            "company": row.get("company", "Unknown"),
            "location": row.get("location", "Unknown"),
            "salary": salary_str if salary_str else "Not provided",
            "link": row.get("job_url", "")
        })
        
    return formatted_jobs
