# Rule: UnusedLocalVariable

### Message:

Variable ''{0}'' defined but not used

### Description:

Detects when a local variable is declared and/or assigned but not used.

### Priority:

3 (was 3)

### Example:

```apex
public Boolean bar(String z) {
        String x = 'some string'; // not used

        String y = 'some other string'; // used in the next line
        return z.equals(y);
    }
```