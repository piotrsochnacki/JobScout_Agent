from scrapers import get_global_jobs, get_polish_jobs
from notifier import send_email_report

def main():
    print("Starting JobScout Daily Search...")
    
    # 1. Fetch from global boards (LinkedIn, Indeed, Glassdoor) via JobSpy
    global_jobs = get_global_jobs()
    print(f"Found {len(global_jobs)} global jobs.")
    
    # 2. Fetch from Polish boards (JustJoinIT mock implementation)
    polish_jobs = get_polish_jobs()
    print(f"Found {len(polish_jobs)} Polish jobs.")
    
    # Combine all jobs
    all_jobs = global_jobs + polish_jobs
    
    # Remove duplicates based on link
    unique_jobs = {job['link']: job for job in all_jobs if job.get('link')}.values()
    final_jobs_list = list(unique_jobs)
    
    print(f"Total unique jobs found: {len(final_jobs_list)}")
    
    # 3. Send email report
    send_email_report(final_jobs_list)

if __name__ == "__main__":
    main()
