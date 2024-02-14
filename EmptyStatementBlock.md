# Rule: EmptyStatementBlock

### Message:

Avoid empty block statements.

### Description:

Empty block statements serve no purpose and should be removed.

### Priority:

3 (was 3)

### Example:

```apex
public class Foo {

   private Integer _bar;

   public void setBar(Integer bar) {
        // empty
   }

}
```