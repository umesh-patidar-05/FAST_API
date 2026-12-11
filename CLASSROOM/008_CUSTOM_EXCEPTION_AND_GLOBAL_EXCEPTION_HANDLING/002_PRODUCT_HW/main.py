from fastapi import FastAPI,Depends,status
from schemas import ProductSchemas
from databasse import Base,engine,get_db
from sqlalchemy.orm import Session
from model import Product
from exceptions import ProductAlreadyExistsException,ProductNotFoundException,InvalidProductDataException
from exception_handler import product_not_found_handler,product_already_exist_handler,invalid_product_data_handler,global_exception_handler

app=FastAPI()

app.add_exception_handler(ProductNotFoundException,product_not_found_handler)
app.add_exception_handler(ProductAlreadyExistsException,product_already_exist_handler)
app.add_exception_handler(InvalidProductDataException,invalid_product_data_handler)
app.add_exception_handler(Exception,global_exception_handler)
Base.metadata.create_all(engine)

@app.post("/products",status_code=status.HTTP_201_CREATED)
def upload_data(product:ProductSchemas,db:Session=Depends(get_db)):
    existing=db.query(Product).filter(Product.id==product.id).first()
    
    if existing:
        raise ProductAlreadyExistsException(existing.id)
    else:
        new_product=Product(id=product.id,name=product.name,price=product.price)
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        
    return new_product


@app.get("/products",status_code=status.HTTP_201_CREATED)
def get_data(db:Session=Depends(get_db)):
    products=db.query(Product).all()
    return products

@app.get("/products/{product_id}",status_code=status.HTTP_201_CREATED)
def get_by_id(product_id:int,db:Session=Depends(get_db)):
    existing=db.query(Product).filter(Product.id==product_id).first()
    
    if existing is None:
            raise ProductNotFoundException(product_id)
        
    return existing
        
        
@app.put("/products/{product_id}",status_code=status.HTTP_201_CREATED)
def update_product(product_id:int,product:ProductSchemas,db:Session=Depends(get_db)):
    existing=db.query(Product).filter(Product.id==product_id).first()
        
    if existing is None:
        raise ProductNotFoundException(product_id)
    else:
        existing.id=product.id
        existing.name=product.name
        existing.price=product.price
        db.commit()
        
    return product

@app.delete("/products/{product_id}",status_code=status.HTTP_201_CREATED)
def delete_product(product_id:int,db:Session=Depends(get_db)):
    existing=db.query(Product).filter(Product.id==product_id).first()
            
    if existing is None:
        raise ProductNotFoundException(product_id)
    else:
        db.delete(existing)
        db.commit()
    return existing