from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
	return {'msg': 'its home'}

@app.get('/student/{r}')
def student_by_rollno(r: int):
	if(r == 93):
		return {
                	'rollno': 93,
                	'div': 'A',
               	        'marks': 92.55
       		 }
	else:
		return {"error": "no student found for rollno"}
@app.get('/check')
def check():
	return {'msg': 'check successful'}
@app.get("/mdshaikh")
def md():
	return {'mdshaikh': 'abhyas kr bhava aapl avgd aahe'}
@app.get('/bros/{n}')
def bros(n: str):
	x = n.strip().lower()
	if(x == 'pranay'):
		return {'bro': 'hello Pranay bhai'}
	elif (x == 'suraj'):
                return {'bro': 'hello suraj  bhai'}
	else:
		return{'error': 'bro is absent'}
@app.get('/shr')
def shr():
	return {'msg for op girl':'you are overpowered'}
