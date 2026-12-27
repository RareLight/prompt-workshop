# From goal to prompt

1. Write the requested result in the recipient's language. Include audience, source boundary and success condition if supplied. Reuse specific wording that carries meaning. Include a role only if it changes judgment or scope.
2. Provide the missing input as a named slot or clearly identify the supplied attachment. Separate instructions, examples and data. Avoid setup questions when the user can simply paste the input later.
3. Pick a form that fits. A chat prompt can be one instruction. A repeated template has stable rules and variable slots. An application can separate durable policy from current user input. For an agent, name decisions it owns, what changes need approval, a stopping condition and evidence to return.
4. Add checks that could change the outcome. Compare alternatives on shared criteria using the available evidence. For quantitative comparisons, align units and periods where relevant and identify missing inputs.

**From examples** — Follow explicit requirements first. Replace variable facts with input slots. Check that changing incidental names, places or example order leaves the rules intact. Ask only about conflicting examples that change a decision.

**Example**

> Using only the supplied field notes, write one paragraph for a park ranger. Give the location and date of each sighting where recorded. Distinguish direct observations from secondhand reports. If the observer is uncertain, preserve that uncertainty.
>
> Field notes  
> [paste notes]
