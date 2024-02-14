# Rule: MethodNamingConventions

### Message:

The {0} name ''{1}'' doesn''t match ''{2}''

### Description:

Configurable naming conventions for method declarations. This rule reports
            method declarations which do not match the regex that applies to their
            specific kind (e.g. static method, or test method). Each regex can be
            configured through properties.

            By default this rule uses the standard Apex naming convention (Camel case).

### Priority:

1 (was 1)

### Example:

```apex
public class Foo {
    public void instanceMethod() { } // This is in camel case, so it's ok

    public void INSTANCE_METHOD() { } // This will be reported unless you change the regex
```