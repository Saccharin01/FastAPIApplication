from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controller import product_controller

app = FastAPI(
    title="Trademark FastAPI Application",
    version="1.0.0",
    description="상표 데이터 관리용 API 서버"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",   # Next.js 개발 서버
        "http://127.0.0.1:3000",   # 브라우저별 로컬 접속 대응
    ],
    allow_credentials=True,
    allow_methods=["*"],  # 모든 HTTP 메서드 허용
    allow_headers=["*"],  # 모든 헤더 허용
)

# 라우터 등록
# 하나의 컨트롤러에 여러 경로를 라우팅 하기보다 하나의 경로에 하나의 컨트롤러를 사용할 수 있도록 처리
# example.com/products/ 경로로 들어오는 요청은 product_controller 에서 담당
app.include_router(product_controller.router, prefix="/products", tags=["Products"])

# 서버 헬스 체크용
@app.get("/")
def root():
    return {"message": "FastAPI Application is running!"}