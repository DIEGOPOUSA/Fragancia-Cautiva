-- ─── CATEGORÍAS ──────────────────────────────────────────────────────────
INSERT INTO CATEGORIA (ID, NOMBRE, DESCRIPCION, ACTIVA) VALUES (1, 'Mujer', 'Fragancias florales, gourmand y frutales con foco en versatilidad y estela elegante.', 1);
INSERT INTO CATEGORIA (ID, NOMBRE, DESCRIPCION, ACTIVA) VALUES (2, 'Hombre', 'Perfiles aromáticos, marinos, fougère y amaderados para uso diario o nocturno.', 1);
INSERT INTO CATEGORIA (ID, NOMBRE, DESCRIPCION, ACTIVA) VALUES (3, 'Nicho', 'Selección premium inspirada en composiciones de alta recordación y mayor sofisticación.', 1);

-- ─── PRODUCTOS (PERFUMES) ────────────────────────────────────────────────
INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (1, 'Parfums J00', 'Inspirado en Cloud', 1, 7490, 45, 'Parfums', 'Dulce floral', '35 ml', 'Fragancia femenina envolvente con salida cremosa y matices dulces.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (2, 'Andrew''s F01', 'Similar a 212', 1, 10990, 30, 'Andrew''s', 'Floral almizclado', '50 ml / 100 ml', 'Perfume versátil de perfil limpio y urbano.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (3, 'Andrew''s M01', 'Similar a 212 Men', 2, 10990, 28, 'Andrew''s', 'Aromático amaderado', '50 ml / 100 ml', 'Composición masculina de salida fresca y fondo cálido.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (4, 'Parfums Q01', 'Inspirado en English Pear & Freesia', 3, 24990, 15, 'Parfums', 'Frutal floral', '100 ml', 'Fragancia premium con acorde de pera madura y flores transparentes.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (5, 'Andrew''s F52', 'Similar a La Bomba', 1, 10990, 22, 'Andrew''s', 'Ámbar floral', '50 ml / 100 ml', 'Perfume intenso y seductor con perfil dulce especiado.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (6, 'Andrew''s F25', 'Similar a Bianco Latte', 1, 10990, 35, 'Andrew''s', 'Gourmand', '50 ml / 100 ml', 'Inspiración gourmand con faceta cremosa y avainillada.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (7, 'Parfums H20', 'Inspirado en Acqua di Giò Profondo', 2, 5990, 50, 'Parfums', 'Aromático marino', '35 ml / 100 ml', 'Aroma masculino fresco con matiz marino y fondo profundo.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (8, 'Andrew''s F07', 'Similar a Angel Nova', 1, 10990, 20, 'Andrew''s', 'Frutal floral', '50 ml / 100 ml', 'Fragancia vibrante y juvenil con dulzor afrutado.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (9, 'Parfums F01', 'Inspirado en Paloma Picasso', 1, 5990, 40, 'Parfums', 'Chipre floral', '35 ml / 100 ml', 'Interpretación clásica con carácter y profundidad floral.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (10, 'Parfums H01', 'Inspirado en Drakkar Noir', 2, 5990, 38, 'Parfums', 'Fougère aromático', '35 ml / 100 ml', 'Perfil masculino tradicional, limpio y potente.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (11, 'Parfums Q52', 'Inspirado en Ombré Leather', 3, 21990, 12, 'Parfums', 'Cuero ambarado', '100 ml', 'Fragancia de cuero intensa, sofisticada y contemporánea.', 1, SYSDATE);

INSERT INTO PRODUCTO (ID, NOMBRE, INSPIRACION, CATEGORIA_ID, PRECIO, STOCK, MARCA, FAMILIA_OLFATIVA, TAMANOS, DESCRIPCION, ACTIVO, FECHA_CREACION)
VALUES (12, 'Andrew''s M03', 'Similar a 212 VIP Men', 2, 10990, 25, 'Andrew''s', 'Ámbar amaderado', '50 ml / 100 ml', 'Perfume nocturno y moderno con perfil cálido y especiado.', 1, SYSDATE);

COMMIT;

-- =========================================================================
-- Nota: Si los IDs generan conflicto con las secuencias de Django,
-- puedes omitir el campo ID y dejar que Oracle los auto-genere.
-- En ese caso, simplemente quita "ID, " y el valor numérico de cada INSERT.
-- =========================================================================
