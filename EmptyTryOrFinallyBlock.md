# Rule: EmptyTryOrFinallyBlock

### Message:

Avoid empty try or finally blocks

### Description:

Avoid empty try or finally blocks - what's the point?

### Priority:

3 (was 3)

### Example:

```apex
public class Foo {
    public void bar() {
        try {
          // empty !
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}

public class Foo {
    public void bar() {
        try {
            Integer x=2;
        } finally {
            // empty!
        }
    }
}
```