# Rule: AvoidDirectAccessTriggerMap

### Message:

Avoid directly accessing Trigger.old and Trigger.new

### Description:

Avoid directly accessing Trigger.old and Trigger.new as it can lead to a bug. Triggers should be bulkified and iterate through the map to handle the actions for each item separately.

### Priority:

3 (was 3)

### Example:

```apex
trigger AccountTrigger on Account (before insert, before update) {
   Account a = Trigger.new[0]; //Bad: Accessing the trigger array directly is not recommended.

   for ( Account a : Trigger.new ) {
        //Good: Iterate through the trigger.new array instead.
   }
}
```