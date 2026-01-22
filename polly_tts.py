import boto3,time
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

aws_key = os.getenv("AWS_ACCESS_KEY_ID")
aws_secret = os.getenv("AWS_SECRET_ACCESS_KEY")
region = os.getenv("AWS_REGION")

polly = boto3.client(
    "polly",
    aws_access_key_id=aws_key,
    aws_secret_access_key=aws_secret,
    region_name=region
)

start = time.time()
response = polly.synthesize_speech(
    Text="Thank you for calling our customer support center. Please note that this call may be recorded for quality and training purposes. If you are calling regarding an existing service request, kindly have your reference number ready. For billing inquiries, press one. For technical assistance, press two. For all other questions, please stay on the line, and one of our representatives will assist you shortly",
    OutputFormat="mp3",
    VoiceId="Joanna",      # ✅ FOREIGN FEMALE
    SampleRate="8000"      # telephony-ready
)

with open("out.mp3", "wb") as file:
    file.write(response["AudioStream"].read())

end = time.time()

print("Audio saved as out.mp3")
print("Latency:", (end-start)*1000, "ms")

