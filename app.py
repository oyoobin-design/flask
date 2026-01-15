#app.py에 뭘 해야 flask가 실행되는지
#팀프로젝트 -> 버전을 먼저 정하기 -> 그다음 pip install flask 해야 다른사람것에서도 돌아감

from flask import Flask,render_template #flask 불러오기. flask=프레임워크 = 홈페이지 만드는것임

#플라스크는 프레임워크를 가지고 들어오는것임
app = Flask(__name__) #애플리케이션 객체 생성

@app.route('/') #라우트 데코레이터, URL 경로와 함수 연결 -> 라우팅 = 경로설정
def home(): #뷰 함수 정의
   return render_template('index.html') #render_template 밑줄 그어져있으면 맨 위 import에 추가해줘야함   

# def hello(): #함수를 하나 만들겠다고 정의한것임
#    return "<h1> 안녕 내 홈페이지에 온걸 환영해!! </h1>" #반환값  #프레임워크 = 홈페이지를 만드는 것임 = 홈페이지용 언어를 써야함 
#     #html언어로 작성해야함 '<h1>부터 </h1>'까지가 html언어임

if __name__ == '__main__': #이 파일이 메인 프로그램으로 실행될 때만 아래 코드가 실행됨
   app.run(debug=True) #디버그 모드로 플라스크 애플리케이션 실행

#템플릿


#다 만들고 웹페이지에서 f12, element 누르면 어떤식으로 코드가 짜여졌는지 알 수 있음.(html로 쓰여진 홈페이지만) ->(숨기고 싶은 웹페이지는 react로 감아놓음...)