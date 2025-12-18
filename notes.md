# backend

#### create folder
    mkdir kpa-backend

#### create virtual enviroment and acitvate it:-
    python -m venv venv
    venv\Scripts\activate

#### install fastAPI dependencies
    pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv python-multipart pydantic alembic

#### create empty folder
    app/
    ├── main.py
    ├── database.py
    ├── models.py
    ├── schemas.py
    ├── crud.py
    ├── deps.py
    └── routers/
            └── __init__.py

#### docker me postgreSQL setup kr rha hu

- docker desktop kholo fir terminal open kro or ye command paste kro
    docker run --name kpa-db ^
    -e POSTGRES_USER=kpa_user ^
    -e POSTGRES_PASSWORD=kpa_pass ^
    -e POSTGRES_DB=kpa_db ^
    -p 5432:5432 ^
    -d postgres:15

- ab ek image(postgres) or ek container(kpa-db) ban gya hoga
- command to check container & image created successfully 
    docker ps
- ab container pe click kro fir niche logs me ye dikhega
    ' database system is ready to accept connections ' mtlb ki setup successful hai

#### docker setup done ab (.env) bana k add kro

- .env folder k root me banana or ye add kr dena
    DATABASE_URL=postgresql://kpa_user:kpa_pass@localhost:5432/kpa_db
    UPLOAD_DIR=./uploads


#### next step pydantic ka kaam create pydantic schemas

- Pydantic Schemas (Request + Response models)
- Ye schema ensure karta hai ki:
    * API ko milne wala JSON valid ho
    * API jo response bheje woh exact assignment format me ho
    * Data DB me save karne se pehle validate ho
- Pydantic = FastAPI ka heart ❤️
- Location: app/schemas.py


#### Create CRUD Functions
- Create wheel-specifications entry (POST API)
- Fetch wheel-specifications with filters (GET API)
- Location: /app/crud.py

#### API Routers (end-points banana)

- POST /api/forms/wheel-specifications
- GET /api/forms/wheel-specifications (with filters)
- Location: /app/routers/wheel_specs.py


#### add dependency file in (deps.py)

#### at last main.py me sb import kr k add kro

#### database.py me v content add kr dena yaad se

#### now it's time for POSTMAN API TESTING

- start FastAPI server
    * uvicorn app.main:app --reload

## docker wala chutiyaapa matt krna bhai isse better hai locally postgreSQL setup kr le


## steps after installation
- pgAdmin → Servers → PostgreSQL → Login
- Right-click "Databases" → Create → Database
    * Database name: kpa_db
- Tools → Query Tool (to create users)
    *   CREATE USER kpa_user WITH PASSWORD 'kpa_pass';
        GRANT ALL PRIVILEGES ON DATABASE kpa_db TO kpa_user;
- DONE
- ab .env me databse_url firse update kr de
    * DATABASE_URL=postgresql://kpa_user:kpa_pass@localhost:5433/kpa_db
- bhai port number env me wahi rkhna jo pgadmin me create krte time mila hoga wrna to TATA BYE BYE

#### make sure to create models.py also

### ab jab sb ho chuka hai simply api test karo postman pe or dekho results

## databse me data dekhne k liye
- database -> kpa_db → Schemas → public → Tables
- yaha pe (wheel_specifications) dikhega ye wahi table hai jo models.py ne create kiya
- ispe (right-click) karo fir (view/edit) -> all rows fir dikh jaaega table


#### requirements.txt
- pip freeze > requirement.txt
- isse saare dependencies jo bhi use hui hai sb iss file me save ho jaaegi
- jab bhi project kisi or machine pe leke jana ho to venv create krke
- pip install -r requirement.txt




## backend ko dockerrize kr do

#### make Dockerfile & docker-compose.yml
- run this command: 
    * docker-compose up --build
- ab build krne ki need nahi hai
    * docker-compose up
    * docker-compose down

### agr tu chahte ho ki koi aur ye api bhi test kre to teen steps hai
- Tu apne system me backend ka image bana: 
    * docker build -t kpa-backend .
- Ab us image ko .tar file me save kar:
    * docker save -o kpa-backend.tar kpa-backend
- Us tar file ko dusre system par de de (pendrive, email, drive, etc.)
    * docker load -i kpa-backend.tar
- Fir run:
    * docker-compose up
