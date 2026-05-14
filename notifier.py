import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime
from config import EMAIL_USER, EMAIL_PASS, TARGET_EMAIL

def send_email_report(jobs):
    if not EMAIL_USER or not EMAIL_PASS:
        print("Email credentials not configured. Skipping email.")
        return

    if not jobs:
        print("No jobs found today. Skipping email.")
        return

    msg = MIMEMultipart('alternative')
    msg['Subject'] = f"JobScout Daily Report - {datetime.now().strftime('%Y-%m-%d')}"
    msg['From'] = f"JobScout Agent <{EMAIL_USER}>"
    msg['To'] = TARGET_EMAIL

    html = f"""
    <html>
      <head>
        <style>
          body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
          h2 {{ color: #2c3e50; }}
          .job {{ border-bottom: 1px solid #eee; padding-bottom: 15px; margin-bottom: 15px; }}
          .title {{ font-size: 18px; font-weight: bold; color: #2980b9; }}
          .company {{ font-weight: bold; }}
          .location {{ color: #7f8c8d; }}
          .salary {{ color: #27ae60; font-weight: bold; }}
          .apply-btn {{ display: inline-block; padding: 8px 15px; background-color: #3498db; color: white; text-decoration: none; border-radius: 4px; margin-top: 10px; }}
        </style>
      </head>
      <body>
        <h2>JobScout Daily Report</h2>
        <p>Found {len(jobs)} new jobs matching your criteria.</p>
    """
    
    for job in jobs:
        html += f"""
        <div class="job">
          <div class="title">{job['title']}</div>
          <div><span class="company">{job['company']}</span> - <span class="location">{job['location']}</span></div>
          <div class="salary">{job['salary']}</div>
          <a href="{job['link']}" class="apply-btn">Apply Now</a>
        </div>
        """
        
    html += """
      </body>
    </html>
    """
    
    part = MIMEText(html, 'html')
    msg.attach(part)

    try:
        print(f"Sending email to {TARGET_EMAIL}...")
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, [TARGET_EMAIL], msg.as_string())
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")
