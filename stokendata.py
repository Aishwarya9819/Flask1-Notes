from itsdangerous import URLSafeTimedSerializer
from keys import secret_key,salt
def endata(data):
    serializer=URLSafeTimedSerializer(secret_key)
    return serializer.dumps(data,salt=salt) 
    #dump is for encryption

def dedata(data):
    serializer=URLSafeTimedSerializer(secret_key)
    return serializer.loads(data,salt=salt)
    #loads for decprection

