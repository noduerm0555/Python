CREATE DATABASE CURSO_PYTHON_DB_LEO;
use curso_python_db_leo;
-- tabla categoria
create table categoria(
ID int auto_increment,
NOMBRE varchar(100) not null,
primary key(ID)
);
-- tabla producto
	create table producto(
	ID_producto int auto_increment primary key,
	nombre varchar(150) not null,
	ID_categoria int not null,
	precio_gs int not null check (precio_gs >= 0),
	iva_porcentaje smallint not null check(iva_porcentaje in (0,5,10))
	);
alter table producto add constraint FK_PROD_CAT
foreign key(ID_categoria) references categoria(ID);

create table inventario(
	ID_producto int primary key,
    cantidad int not null default 0 check(cantidad >= 0),
    stock_minimo int not null default 0 check(stock_minimo >= 0),
    constraint fk_inv_product foreign key(ID_producto) references producto(ID_producto)
);

-- DML
-- INSERTAR 3 CATEGORIAS
INSERT INTO CATEGORIA VALUES (default, "Panificados");
INSERT INTO CATEGORIA VALUES (default, "Bebidas");
INSERT INTO CATEGORIA VALUES (default, "Lacteos");
SELECT * FROM CATEGORIA;
-- INSERTAR 3 PRODUCTOS Y SUS INVENTARIO
insert INTO producto VALUES(default, "Pan Felipe", 1, 12000, 10);
select * FROM  producto;

insert INTO inventario values(1, 500, 50); -- INV DE PAN FELIPE
select * from inventario;

insert into producto values(default, "Tropicana", 1, 6500, 10);
select * from producto;

