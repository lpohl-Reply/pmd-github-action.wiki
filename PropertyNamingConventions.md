# Rule: PropertyNamingConventions

### Message:

The {0} name ''{1}'' doesn''t match ''{2}''

### Description:

Configurable naming conventions for property declarations. This rule reports
            property declarations which do not match the regex that applies to their
            specific kind (e.g. static property, or instance property). Each regex can be
            configured through properties.

            By default this rule uses the standard Apex naming convention (Camel case).

### Priority:

1 (was 1)

### Example:

```apex
public class Foo {
    public Integer instanceProperty { get; set; } // This is in camel case, so it's ok

    public Integer INSTANCE_PROPERTY { get; set; } // This will be reported unless you change the regex
}
```