# Rule: NcssTypeCount

### Message:

The type has an NCSS line count of {0}

### Description:

This rule uses the NCSS (Non-Commenting Source Statements) algorithm to determine the number of lines
of code for a given type. NCSS ignores comments, and counts actual statements. Using this algorithm,
lines of code that are split are counted as one.

### Priority:

3 (was 3)

### Example:

```apex
//this class only has 6 NCSS lines
public class Foo extends Bar {
    public Foo() {
        super();





        super.foo();
    }
}
```