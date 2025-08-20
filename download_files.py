import gdown

# Download midmatch_model.pkl
midmatch_url = "https://drive.google.com/uc?id=15xwX4Z-6HdrEovnC2IRJyjmSXVTlUDin"
gdown.download(midmatch_url, "midmatch_model.pkl", quiet=False)

# Download IPL.csv
ipl_url = "https://drive.google.com/uc?id=1OGgge5yAvzS_xQU6dwR6Y3K8QCXJMFiN"
gdown.download(ipl_url, "IPL.csv", quiet=False)
