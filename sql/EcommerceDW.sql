USE EcommerceDW;
GO

CREATE TABLE DimProduct
(
    ProductKey INT NOT NULL,
    StockCode VARCHAR(20) NOT NULL,
    Description VARCHAR(255),

    CONSTRAINT PK_DimProduct
        PRIMARY KEY (ProductKey)
);
GO


CREATE TABLE DimCustomer
(
    CustomerKey INT NOT NULL,
    CustomerID INT NOT NULL,

    CONSTRAINT PK_DimCustomer
        PRIMARY KEY (CustomerKey)
);
GO


CREATE TABLE DimDate
(
    DateKey INT NOT NULL,
    [Date] DATE NOT NULL,
    [Year] INT NOT NULL,
    [Month] INT NOT NULL,
    MonthName VARCHAR(20) NOT NULL,
    Quarter VARCHAR(2) NOT NULL,
    [Day] INT NOT NULL,
    DayName VARCHAR(20) NOT NULL,

    CONSTRAINT PK_DimDate
        PRIMARY KEY (DateKey)
);
GO



CREATE TABLE DimCountry
(
    CountryKey INT NOT NULL,
    Country VARCHAR(100) NOT NULL,

    CONSTRAINT PK_DimCountry
        PRIMARY KEY (CountryKey)
);
GO

CREATE TABLE FactSales
(
    SalesLineID INT NOT NULL,
    InvoiceNo VARCHAR(20) NOT NULL,

    ProductKey INT NOT NULL,
    CustomerKey INT NOT NULL,
    DateKey INT NOT NULL,
    CountryKey INT NOT NULL,

    Quantity INT NOT NULL,
    UnitPrice DECIMAL(18,2) NOT NULL,
    Revenue DECIMAL(18,2) NOT NULL,

    TransactionType VARCHAR(20) NOT NULL,

    CONSTRAINT PK_FactSales
        PRIMARY KEY (SalesLineID),

    CONSTRAINT FK_FactSales_Product
        FOREIGN KEY (ProductKey)
        REFERENCES DimProduct(ProductKey),

    CONSTRAINT FK_FactSales_Customer
        FOREIGN KEY (CustomerKey)
        REFERENCES DimCustomer(CustomerKey),

    CONSTRAINT FK_FactSales_Date
        FOREIGN KEY (DateKey)
        REFERENCES DimDate(DateKey),

    CONSTRAINT FK_FactSales_Country
        FOREIGN KEY (CountryKey)
        REFERENCES DimCountry(CountryKey)
);
