# DME Mapping Specification

## 1. Introduction
DME is a configurable data mapping engine designed to transform structured data from one representation into another.

The primary objective of DME is to separate data mapping logic from application code by allowing users to define mapping rules through configuration files.

The engine should be independent of the data source, destination and business domain.
## 2. Configuration Structure
Mapping configurations are defined with YAML.

Each configuration consist of two blocks: 

- Metadata describing the mapping configuration.
- Mapping rules defining how source data is converted into target data.

```yaml
metadata:
  name: example_mapping
  description: "showcase"
  
fields:
  - source: customer.id
    target: id
```
    
## 3. Mapping Metadata
Metadata provides descriptive information about a mapping configuration.

Metadata does not directly affect the mapping process.

## 4. Field Mapping
A field mapping defines the relationship between a source value and a target field.

Each mapping rule specifies where the source value should be retrieved from and where
it should be placed in the output structure.

Each field mapping must define a target and either a source or a constant value.

A field mapping cannot define both a source and a constant value.

Default values can only be defined for mappings with a source field.

Fields that are not explicitly mapped are excluded from the output structure.
## 5. Path Syntax
DME is using dot notation to access nested fields within structured data.

For example:
```yaml
- source: customer.address.city
  target: shipping.city
```
Nested target structures are created automatically when they do not exist.

If a source path cannot be resolved and no default value is defined, the mapping engine raises an error.

The initial implementation supports dictionary traversal using dot notation.

## 6. Default and Constant Values
Default values allow the engine to provide a fallback when a source field is missing, 
not when its value is null, empty, zero or false.
```yaml
- source: customer.country
  target: country
  default: UK
```
Constant values allow predefined values to be assigned without retrieving data from the source.
```yaml
- target: status
  constant: Active
```
## 7. Transformations
Transformations will allow the source values to be modified before assigning to target structure.

```yaml
- source: customer.name
  target: full_name
  transformations:
    - strip
    - uppercase
```
Transformations are executed sequentially in the order in which they are defined.
## 8. Error Handling
DME will provide meaningful error messages when mapping execution fails.

The initial implementation will use a fail-fast approach, terminating execution when 
an error is encountered.
## 9. Examples
### Source Data
```json
{
  "customer": {
    "id": 1001,
    "name": "John Smith",
    "address": {
      "city": "London"
    }
  }
}
```
### Mapping Configuration

```yaml
metadata:
  name: customer_mapping
  description: ""
  
fields:
  - source: customer.id
    target: id
    
  - source: customer.name
    target: full_name
    transformations:
      - title
      - strip
  
  - source: customer.address.city
    target: address.city
    
  - target: status
    constant: Active
```

### Expected Output

```json
{
  "id": 1001,
  "full_name": "John Smith",
  "address": {
    "city": "London"
  },
  "status": "Active"
}
```