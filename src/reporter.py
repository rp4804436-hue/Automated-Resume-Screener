import pandas as pd

def generate_report(filenames, scores):
    df = pd.DataFrame({
        "Candidate Name": filenames,
        "Match Score (%)": [round(s * 100, 2) for s in scores]
    })
    
    # Add status based on a 40% threshold
    df['Status'] = df['Match Score (%)'].apply(
        lambda x: '✅ Shortlisted' if x >= 40 else '❌ Rejected'
    )
    
    return df.sort_values(by="Match Score (%)", ascending=False)