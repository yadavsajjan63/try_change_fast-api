from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

class emp(BaseModel):
	empid: int
	name: str
	salary: float

app = FastAPI()

@app.post("/emp")
def get_emp(emp: emp):
	return {
		'emp_name': emp.name,
		'info': emp
	}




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


@app.get("/students")
def get_students(department: str = "all", limit: int = 10):
	return {
		'department': department,
		'students':[
			'raj','shyam','suresh'
		],
		'limit': limit
	}

@app.get("/predict")
def predict(hours_studied: int = 0, attendance: int = 0):
		score_predicted = hours_studied * 8 + attendance * 0.2
		return {
			'hours studied': hours_studied,
			'attendance': attendance,
			'predicted_score': score_predicted
		}

@app.get("/factorial")
def fact(n: int = 5):

    if n < 0:
        raise HTTPException(
            status_code=400,
            detail="Number cannot be negative"
        )

    ans = 1

    for i in range(1, n + 1):
        ans *= i

    return {
        "number": n,
        "factorial": ans
    }
@app.get("/fibonacci")
def fibonacci(n: int = Query(default = 5, ge = 0)):
	if n == 0:
		return {'number': n, 'sequence': []}
	l = [0]
	n1 = 0
	n2 = 1
	for i in range(n-1):
		x = n1+n2
		l.append(x)
		n1 = n2
		n2 = x
	return {'number': n,
		'sequence':l
	}
