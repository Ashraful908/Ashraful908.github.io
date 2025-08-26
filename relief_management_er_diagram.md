# Relief Management System ER Diagram

```mermaid
erDiagram
    Affected_Person {
        string Person_id PK
        string Name
        string Contact
        string Location
        date Registration_date
        int Family_size
        string Special_need
    }
    
    Relief_Request {
        string Request_id PK
        string Urgency_level
        string Request_type
        string Status
        string Description
        string Person_id FK
    }
    
    Aid_Package {
        string Package_id PK
        string Package_status
        datetime Dispatch_Time
        boolean Delivery_Confirmation
        string Request_id FK
        string Volunteer_id FK
    }
    
    Volunteer {
        string Volunteer_id PK
        string Name
        string Skills
        string Available_status
        string Assigned_zone
    }
    
    Package_Content {
        string Content_id PK
        int Quantity
        string Quantity_unit
        date Expiry_date
        string Package_id FK
        string Item_id FK
    }
    
    Relief_Item {
        string Item_id PK
        string Item_name
        string Category
    }
    
    Warehouse {
        string Warehouse_id PK
        string Location
        string Contact
        int Capacity
        int Current_capacity
    }
    
    Inventory {
        string Inventory_id PK
        int Quantity_available
        date Expiry_date
        date Restock_date
        string Warehouse_id FK
        string Item_id FK
    }

    %% Relationships with cardinalities
    Affected_Person ||--o{ Relief_Request : "Makes (1:N)"
    Relief_Request ||--|| Aid_Package : "Is_fulfilled_by (1:1)"
    Aid_Package }o--|| Volunteer : "Is_delivered_by (N:1)"
    Aid_Package ||--o{ Package_Content : "Contains (1:N)"
    Package_Content }o--|| Relief_Item : "Uses (N:1)"
    Volunteer }o--o{ Warehouse : "Operates_at (1:N)"
    Warehouse ||--o{ Inventory : "Stores (1:N)"
    Relief_Item ||--o{ Inventory : "Is_listed_in (1:N)"
```

## Entity Descriptions

### Core Entities
- **Affected_Person**: Individuals or families receiving aid
- **Relief_Request**: Requests for aid made by affected persons
- **Aid_Package**: Packages of aid items delivered to fulfill requests

### Supporting Entities
- **Volunteer**: Individuals who deliver aid or operate at warehouses
- **Package_Content**: Specific items within aid packages
- **Relief_Item**: Generic types of items available for relief
- **Warehouse**: Storage facilities for relief items
- **Inventory**: Stock records of specific items at warehouses

## Key Relationships
1. **Affected Person → Relief Request**: One person can make multiple requests
2. **Relief Request → Aid Package**: Each request is fulfilled by exactly one package
3. **Aid Package → Volunteer**: Multiple packages can be delivered by one volunteer
4. **Aid Package → Package Content**: One package contains multiple items
5. **Package Content → Relief Item**: Multiple package contents can use the same item type
6. **Volunteer ↔ Warehouse**: Many-to-many relationship for operations
7. **Warehouse → Inventory**: One warehouse stores multiple inventory records
8. **Relief Item → Inventory**: One item type can be in multiple inventory records