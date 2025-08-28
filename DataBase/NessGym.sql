SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;

CREATE SCHEMA IF NOT EXISTS `nessgym` DEFAULT CHARACTER SET utf8 ;
USE `nessgym` ;

-- -----------------------------------------------------
-- Tabla Usuario
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `nessgym`.`Usuario` (
  `idUsuario` INT NOT NULL AUTO_INCREMENT,
  `nombre_usuario` VARCHAR(15) NOT NULL,
  `contraseña` VARCHAR(10) NOT NULL,
  PRIMARY KEY (`idUsuario`),
  UNIQUE INDEX `idUsuario_UNIQUE` (`idUsuario` ASC) VISIBLE,
  UNIQUE INDEX `Nombre_Usuario_UNIQUE` (`nombre_usuario` ASC) VISIBLE,
  UNIQUE INDEX `contraseña_UNIQUE` (`contraseña` ASC) VISIBLE)
ENGINE = InnoDB;

-- -----------------------------------------------------
-- Registro de usuario Administrador
-- -----------------------------------------------------
INSERT INTO Usuario (nombre_usuario, contraseña) VALUES ('ne1ss0_', 'Nel50n@');

-- -----------------------------------------------------
-- Tabla Cliente
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `nessgym`.`Cliente` (
  `idCliente` INT NOT NULL AUTO_INCREMENT,
  `estado` ENUM("Activo", "Desactivo") DEFAULT "Activo",
  `nombre_cliente` VARCHAR(45) NOT NULL,
  `apellido_cliente` VARCHAR(55) NOT NULL,
  `cedula_cliente` VARCHAR(8) NOT NULL,
  `edad_cliente` INT NOT NULL,
  `fecha_nacimiento_cliente` DATE NOT NULL,
  `direccion_cliente` TINYTEXT NOT NULL,
  `genero_cliente` ENUM("Femenino", "Masculino") NOT NULL,
  `ocupacion_cliente` VARCHAR(80) NULL,
  `email_cliente` VARCHAR(70) NOT NULL,
  `telefono_cliente` VARCHAR(12) NOT NULL,
  `telefono_opcional_cliente` VARCHAR(12) NOT NULL,
  PRIMARY KEY (`idCliente`),
  UNIQUE INDEX `idCliente_UNIQUE` (`idCliente` ASC) VISIBLE,
  UNIQUE INDEX `cedula_cliente_UNIQUE` (`cedula_cliente` ASC) VISIBLE,
  UNIQUE INDEX `email_cliente_UNIQUE` (`email_cliente` ASC) VISIBLE)
ENGINE = InnoDB;

-- -----------------------------------------------------
-- Tabla Pagos
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `nessgym`.`Pagos` (
  `idPagos` INT NOT NULL AUTO_INCREMENT,
  `idCliente` INT NOT NULL,
  `estado` ENUM("Activo", "Desactivo") DEFAULT "Activo",
  `meses_cancelados` ENUM("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre") NOT NULL,
  `monto_cancelado` DECIMAL(10,3) NOT NULL,
  `tipo_moneda` ENUM("Dolares", "Bolivares", "Pesos") NOT NULL,
  `fecha_pago` DATE NOT NULL,
  `tipo_pago` ENUM("Transferencia", "Pagomovil", "Efectivo") NOT NULL,
  `num_tarjeta` VARCHAR(20) NULL,
  `banco_pago` VARCHAR(45) NULL,
  PRIMARY KEY (`idPagos`),
  UNIQUE INDEX `idPagos_UNIQUE` (`idPagos` ASC) VISIBLE,
  INDEX `idCliente_idx` (`idCliente` ASC) VISIBLE,
  CONSTRAINT `fk_idCliente`
    FOREIGN KEY (`idCliente`)
    REFERENCES `nessgym`.`Cliente` (`idCliente`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB;

-- -----------------------------------------------------
-- Tabla Cliente_f
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `nessgym`.`Cliente_f` (
  `id_cliente` INT NOT NULL,
  `estado` ENUM("Activo", "Desactivo") DEFAULT "Activo",
  `fecha_parto` DATE NOT NULL,
  PRIMARY KEY (`id_cliente`),
  INDEX `id_cliente_idx` (`id_cliente` ASC) VISIBLE,
  CONSTRAINT `fk_id_cliente`
    FOREIGN KEY (`id_cliente`)
    REFERENCES `nessgym`.`Cliente` (`idCliente`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB;

-- -----------------------------------------------------
-- Tabla Cliente_historial
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `nessgym`.`Cliente_historial` (
  `id_historial_cliente` INT NOT NULL,
  `estado` ENUM("Activo", "Desactivo") DEFAULT "Activo",
  `altura_cliente` FLOAT NOT NULL,
  `peso_cliente` FLOAT NOT NULL,
  `enfermedad_cronica_cliente` ENUM("no", "si") NOT NULL,
  `enfermedad_cronica` VARCHAR(150) NULL,
  `mecicamento_cliente` VARCHAR(100) NULL,
  `alergias_cliente` ENUM("no", "si") NULL,
  `tipo_de_alergia` VARCHAR(100) NULL,
  `accidente_patologia_cliente` ENUM("no", "si") NULL,
  `accidente_patologia` VARCHAR(100) NULL,
  `deporte_cliente` ENUM("no", "si") NULL,
  `problemas_cliente` VARCHAR(100) NULL,
  `caso_de_embarazo` ENUM("no", "si") NULL,
  PRIMARY KEY (`id_historial_cliente`),
  INDEX `id_historial_cliente_idx` (`id_historial_cliente` ASC) VISIBLE,
  CONSTRAINT `fk_id_historial_cliente`
    FOREIGN KEY (`id_historial_cliente`)
    REFERENCES `nessgym`.`Cliente` (`idCliente`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB;

-- -----------------------------------------------------
-- Tabla Cliente_has_Pagos
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `nessgym`.`Cliente_has_Pagos` (
  `Cliente_idCliente` INT NOT NULL,
  `Pagos_idPagos` INT NOT NULL,
  PRIMARY KEY (`Cliente_idCliente`, `Pagos_idPagos`),
  INDEX `fk_Cliente_has_Pagos_Pagos1_idx` (`Pagos_idPagos` ASC) VISIBLE,
  INDEX `fk_Cliente_has_Pagos_Cliente1_idx` (`Cliente_idCliente` ASC) VISIBLE,
  CONSTRAINT `fk_Cliente_has_Pagos_Cliente1`
    FOREIGN KEY (`Cliente_idCliente`)
    REFERENCES `nesgym`.`Cliente` (`idCliente`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_Cliente_has_Pagos_Pagos1`
    FOREIGN KEY (`Pagos_idPagos`)
    REFERENCES `nessgym`.`Pagos` (`idPagos`)
    ON DELETE CASCADE
    ON UPDATE CASCADE)
ENGINE = InnoDB;

SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;