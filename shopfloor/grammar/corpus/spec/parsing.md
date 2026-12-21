# parsing: every live line with its intended reading

## r1
From: b369 r1.

```reading
When the person parses a requirement that conforms to the language reference, the language service shall complete the request.
shall [x1: agent the person (constant), x3: artifact the language reference (constant), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    conforms(x2, x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r2
From: b369 r2.

```reading
When the person parses a requirement that conforms to the language reference with the logical form, the language service shall return one logical form of the requirement and complete the request.
shall [x1: agent the person (constant), x3: artifact the language reference (constant), x4: service the language service (constant), x6: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    conforms(x2, x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response
    count exactly 1 [x5: logical form]
      of(x5, x2)
      scope
        return(e2, subject: x4, object: x5)
    complete(e3, subject: x4, object: x6)
```

## r3
From: b369 r3.

```reading
If the person parses a requirement that does not conform to the language reference, then the language service shall refuse the request and name the requirement.
shall [x1: agent the person (constant), x3: artifact the language reference (constant), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: requirement]
    not
      conforms(x2, x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r5
From: b369 r5.

```reading
If the person parses a requirement that violates a reading rule, then the language service shall refuse the request and name the reading rule.
shall [x1: agent the person (constant), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: requirement, x3: reading rule]
    violate(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r6
From: b369 r6.

```reading
If the person parses a requirement that uses a construct that has no catalogue entry, then the language service shall refuse the request and name the construct.
shall [x1: agent the person (constant), x5: service the language service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: requirement, x3: construct]
    not [x4: catalogue entry]
      of(x4, x3)
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r7
From: b369 r7.

```reading
If the person parses a fragment, then the language service shall refuse the request, name the fragment and return a term.
shall [x1: agent the person (constant), x3: service the language service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x2: fragment]
    request(e1, language.parse, subject: x1, object: x2)
  response [x5: term]
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
    return(e4, subject: x3, object: x5)
```

## r8
From: b369 r8.

```reading
While the corpus holds a logical form of a requirement, when the person parses the requirement with the logical form, the language service shall return the logical form.
shall [x1: corpus "the corpus of the bounded context the command runs in" (indexical), x4: agent the person (constant), x5: service the language service (constant)]
  while [x2: logical form, x3: requirement]
    of(x2, x3)
    in(x2, x1)
  when
    request(e1, language.parse, subject: x4, object: x3)
    param(e1, logical form, on)
  response
    return(e2, subject: x5, object: x2)
```

## r9
From: b369 r9.

```reading
While a parse cache holds the parse of a requirement, when the person parses the requirement, the language service shall return the parse of the requirement, keep no compiled grammar and complete the request.
shall [x4: agent the person (constant), x5: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: parse cache, x2: requirement, x3: parse]
    of(x3, x2)
    in(x3, x1)
  when
    request(e1, language.parse, subject: x4, object: x2)
  response
    return(e2, subject: x5, object: x3)
    not [x6: compiled grammar]
      keep(e3, subject: x5, object: x6)
    complete(e4, subject: x5, object: x7)
```

## r10
From: b369 r10.

```reading
While a requirement has a parse that no parse cache holds, when the person parses the requirement, the language service shall keep a parse cache and complete the request.
shall [x4: agent the person (constant), x5: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: parse]
    not [x3: parse cache]
      in(x2, x3)
    of(x2, x1)
  when
    request(e1, language.parse, subject: x4, object: x1)
  response [x6: parse cache]
    keep(e2, subject: x5, object: x6)
    complete(e3, subject: x5, object: x7)
```

## r11
From: b369 r11.

```reading
While a requirement has a parse that no parse cache holds and the compiled grammar of the requirement exists, when the person parses the requirement, the language service shall keep no compiled grammar and complete the request.
shall [x5: agent the person (constant), x6: service the language service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: parse, x4: compiled grammar]
    not [x3: parse cache]
      in(x2, x3)
    of(x2, x1)
    of(x4, x1)
    exists(x4)
  when
    request(e1, language.parse, subject: x5, object: x1)
  response
    not [x7: compiled grammar]
      keep(e2, subject: x6, object: x7)
    complete(e3, subject: x6, object: x8)
```

## r12
From: b370 r12.

```reading
When the person parses a requirement that uses `order-by` with the logical form, the language service shall return a logical form that uses an order of a member of a collection.
shall [x1: agent the person (constant), x3: thing `order-by` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: order, x7: member, x8: collection]
    of(x7, x8)
    of(x6, x7)
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r13
From: b420 r13.

```reading
While a verb has two frames, when the person parses a requirement that uses a frame of the verb, the language service shall return one logical form of the requirement and complete the request.
shall [x4: agent the person (constant), x7: service the language service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: verb, x2: frame, x3: frame]
    of(x2, x1)
    distinct(x3, x2)
    of(x3, x1)
  when [x5: requirement, x6: frame]
    of(x6, x1)
    use(subject: x5, object: x6)
    request(e1, language.parse, subject: x4, object: x5)
  response
    count exactly 1 [x8: logical form]
      of(x8, x5)
      scope
        return(e2, subject: x7, object: x8)
    complete(e3, subject: x7, object: x9)
```

## r14
From: b420 r14.

```reading
If the person parses a requirement that has a plural object, then the language service shall refuse the request and name the requirement.
shall [x1: agent the person (constant), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: requirement, x3: plural object]
    of(x3, x2)
    request(e1, language.parse, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r15
Retires: r4. From: b420 r15.

```reading
If the person parses a requirement that has more than one logical form, then the language service shall refuse the request and name the requirement and the ambiguous text of the requirement.
shall [x1: agent the person (constant), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: requirement]
    count more than 1 [x3: logical form]
      scope
        of(x3, x2)
    request(e1, language.parse, subject: x1, object: x2)
  response [x6: ambiguous text]
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
    of(x6, x2)
    name(e4, subject: x4, object: x6)
```

## r16
From: b420 r16.

```reading
If the person parses a requirement whose ambiguous text uses two frames of a verb, then the language service shall refuse the request and name every frame that the ambiguous text uses.
shall [x1: agent the person (constant), x7: service the language service (constant), x8: request "the request the trigger makes" (indexical)]
  if [x2: requirement, x3: ambiguous text, x4: frame, x5: verb, x6: frame]
    of(x3, x2)
    of(x4, x5)
    use(subject: x3, object: x4)
    distinct(x6, x4)
    of(x6, x5)
    use(subject: x3, object: x6)
    request(e1, language.parse, subject: x1, object: x2)
  response
    refuse(e2, subject: x7, object: x8)
    every [x9: frame]
      use(subject: x3, object: x9)
      scope
        name(e3, subject: x7, object: x9)
```

## r17
From: b418 r17.

```reading
When the person parses a requirement that uses `param-of`, the language service shall complete the request.
shall [x1: agent the person (constant), x3: thing `param-of` (parameter), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r18
From: b418 r18.

```reading
When the person parses a requirement that uses `param-of` with the logical form, the language service shall return a logical form that holds a value in use.
shall [x1: agent the person (constant), x3: thing `param-of` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: value in use]
    in(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r19
From: b452 r19.

```reading
While an item holds a term, when the person previews a requirement that uses the term for the item, the language service shall complete the request.
shall [x3: agent the person (constant), x5: service the language service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: term]
    in(x2, x1)
  when [x4: requirement]
    use(subject: x4, object: x2)
    request(e1, language.preview, subject: x3, object: x4, for: x1)
  response
    complete(e2, subject: x5, object: x6)
```

## r20
From: b452 r20.

```reading
While an item holds a term, when the person previews a requirement that uses the term for the item with the logical form, the language service shall return one logical form of the requirement and complete the request.
shall [x3: agent the person (constant), x5: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: term]
    in(x2, x1)
  when [x4: requirement]
    use(subject: x4, object: x2)
    request(e1, language.preview, subject: x3, object: x4, for: x1)
    param(e1, logical form, on)
  response
    count exactly 1 [x6: logical form]
      of(x6, x4)
      scope
        return(e2, subject: x5, object: x6)
    complete(e3, subject: x5, object: x7)
```

## r22
From: b452 r22.

```reading
If the person previews a requirement that does not conform to the language reference for an item, then the language service shall refuse the request and name the requirement.
shall [x1: agent the person (constant), x3: artifact the language reference (constant), x5: service the language service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: requirement, x4: item]
    not
      conforms(x2, x3)
    request(e1, language.preview, subject: x1, object: x2, for: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r23
From: b543 r23.

```reading
When the person parses a requirement that uses `response-request`, the language service shall complete the request.
shall [x1: agent the person (constant), x3: thing `response-request` (parameter), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r24
From: b543 r24.

```reading
When the person parses a requirement that uses `response-request` with the logical form, the language service shall return a logical form that uses `request-params`.
shall [x1: agent the person (constant), x3: thing `response-request` (parameter), x4: service the language service (constant), x6: thing `request-params` (parameter)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r25
From: b626 r25.

```reading
When the person parses a requirement that uses `reply-trigger`, the language service shall complete the request.
shall [x1: agent the person (constant), x3: thing `reply-trigger` (parameter), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r26
From: b626 r26.

```reading
When the person parses a requirement that uses `reply-trigger` with the logical form, the language service shall return a logical form that holds a replied request.
shall [x1: agent the person (constant), x3: thing `reply-trigger` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: replied request]
    in(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r27
From: b726 r27.

```reading
While a requirement uses `reply-trigger` and the requirement has a plural object, if the person parses the requirement, then the language service shall refuse the request and name the requirement.
shall [x2: thing `reply-trigger` (parameter), x4: agent the person (constant), x5: service the language service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x3: plural object]
    use(subject: x1, object: x2)
    of(x3, x1)
  if
    request(e1, language.parse, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r28
From: b727 r28.

```reading
When the person parses a requirement that uses `reply-failure` with the logical form, the language service shall return a logical form that holds a replied request.
shall [x1: agent the person (constant), x3: thing `reply-failure` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: replied request]
    in(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r29
From: b727 r29.

```reading
When the person parses a requirement that uses `reply-failure`, the language service shall complete the request.
shall [x1: agent the person (constant), x3: thing `reply-failure` (parameter), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r30
From: b847 r30.

```reading
While a term redefines the `request` pack, when the person parses a requirement that uses the term, the language service shall return one logical form of the requirement and complete the request.
shall [x2: pack `request` (constant), x3: agent the person (constant), x5: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: term]
    redefine(subject: x1, object: x2)
  when [x4: requirement]
    use(subject: x4, object: x1)
    request(e1, language.parse, subject: x3, object: x4)
  response
    count exactly 1 [x6: logical form]
      of(x6, x4)
      scope
        return(e2, subject: x5, object: x6)
    complete(e3, subject: x5, object: x7)
```

## r31
From: b847 r31.

```reading
While a term redefines the `request` pack, when the person parses a requirement that uses a term that the pack has, the language service shall return one logical form of the requirement and complete the request.
shall [x2: pack `request` (constant), x3: agent the person (constant), x6: service the language service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: term]
    redefine(subject: x1, object: x2)
  when [x4: requirement, x5: term]
    of(x5, x2)
    use(subject: x4, object: x5)
    request(e1, language.parse, subject: x3, object: x4)
  response
    count exactly 1 [x7: logical form]
      of(x7, x4)
      scope
        return(e2, subject: x6, object: x7)
    complete(e3, subject: x6, object: x8)
```

## r32
From: b927 r32.

```reading
While this specification has an old modules folder that holds a model file, if the person parses a requirement, then the language service shall refuse the request and name the old modules folder.
shall [x1: specification "the specification of this bounded context" (indexical), x4: agent the person (constant), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: old modules folder, x3: model file]
    in(x3, x2)
    of(x2, x1)
  if [x5: requirement]
    request(e1, language.parse, subject: x4, object: x5)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r33
From: b1143 r33.

```reading
If the person parses a requirement whose subject has a word that no term has, then the language service shall refuse the request and name the word and the vocabulary-entry form.
shall [x1: agent the person (constant), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical), x8: artifact the vocabulary-entry form (constant)]
  if [x2: requirement, x3: subject, x4: word]
    of(x3, x2)
    not [x5: term]
      of(x4, x5)
    of(x4, x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
    name(e4, subject: x6, object: x8)
```

## r34
From: b1143 r34.

```reading
If the person previews a requirement whose subject has a word that no term has for an item, then the language service shall refuse the request and name the word and the vocabulary-entry form.
shall [x1: agent the person (constant), x7: service the language service (constant), x8: request "the request the trigger makes" (indexical), x9: artifact the vocabulary-entry form (constant)]
  if [x2: requirement, x3: subject, x4: word, x6: item]
    of(x3, x2)
    not [x5: term]
      of(x4, x5)
    of(x4, x3)
    request(e1, language.preview, subject: x1, object: x2, for: x6)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    name(e4, subject: x7, object: x9)
```

## r35
From: b93 r35.

```reading
While a verb has no participle form, when the person parses a requirement that uses a perfect of the verb, the language service shall complete the request.
shall [x3: agent the person (constant), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: verb]
    not [x2: participle form]
      of(x2, x1)
  when [x4: requirement, x5: perfect]
    of(x5, x1)
    use(subject: x4, object: x5)
    request(e1, language.parse, subject: x3, object: x4)
  response
    complete(e2, subject: x6, object: x7)
```

## r36
From: b93 r36.

```reading
While a verb has no participle form, if the person parses a requirement that uses a passive form of the verb, then the language service shall refuse the request and name the verb.
shall [x3: agent the person (constant), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: verb]
    not [x2: participle form]
      of(x2, x1)
  if [x4: requirement, x5: passive form]
    of(x5, x1)
    use(subject: x4, object: x5)
    request(e1, language.parse, subject: x3, object: x4)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
```

## r37
From: b230 r37.

```reading
When the person parses a requirement that uses `of-relation-again` with the logical form, the language service shall return a logical form that holds a shared image.
shall [x1: agent the person (constant), x3: thing `of-relation-again` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: shared image]
    in(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r38
From: b111 r38.

```reading
While a frame of a verb has a preposition and a requirement uses the verb and the requirement omits the preposition, if the person parses the requirement, then the language service shall refuse the request and name the verb and the preposition.
shall [x5: agent the person (constant), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: frame, x2: verb, x3: preposition, x4: requirement]
    of(x1, x2)
    of(x3, x1)
    use(subject: x4, object: x2)
    omit(subject: x4, object: x3)
  if
    request(e1, language.parse, subject: x5, object: x4)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x3)
```

## r39
From: b176 r39.

```reading
While a requirement uses a verb and the verb does not agree with the subject of the requirement, if the person parses the requirement, then the language service shall refuse the request and name the verb.
shall [x4: agent the person (constant), x5: service the language service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: verb, x3: subject]
    use(subject: x1, object: x2)
    of(x3, x1)
    not
      agree(subject: x2, with: x3)
  if
    request(e1, language.parse, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r40
From: i1228 r40.

```reading
When the person parses a requirement that uses `reply-result`, the language service shall complete the request.
shall [x1: agent the person (constant), x3: thing `reply-result` (parameter), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r41
From: i1228 r41.

```reading
When the person parses a requirement that uses `reply-result` with the logical form, the language service shall return a logical form that holds a reply result.
shall [x1: agent the person (constant), x3: thing `reply-result` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: reply result]
    in(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r42
From: i1228 r42.

```reading
While a requirement has a reply result and the requirement uses `reply-result` and an operation and no operation outcome of the operation yields the reply result, if the person parses the requirement, then the language service shall refuse the request and name the reply result.
shall [x3: thing `reply-result` (parameter), x6: agent the person (constant), x7: service the language service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: reply result, x4: operation]
    of(x2, x1)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    not [x5: operation outcome]
      of(x5, x4)
      yield(subject: x5, object: x2)
  if
    request(e1, language.parse, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r43
From: i1231 r43.

```reading
When the person parses a requirement that uses `fan-out-request`, the language service shall complete the request.
shall [x1: agent the person (constant), x3: thing `fan-out-request` (parameter), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r44
From: i1231 r44.

```reading
When the person parses a requirement that uses `fan-out-request` with the logical form, the language service shall return a logical form that holds a fan-out.
shall [x1: agent the person (constant), x3: thing `fan-out-request` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: fan-out]
    in(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r45
From: i1231 r45.

```reading
While a requirement uses `response-request` and `count` and the requirement has a plural object, if the person parses the requirement, then the language service shall refuse the request and name the requirement.
shall [x2: thing `response-request` (parameter), x3: thing `count` (constant), x5: agent the person (constant), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x4: plural object]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    of(x4, x1)
  if
    request(e1, language.parse, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
```

## r46
From: i1229 r46.

```reading
When the person parses a requirement that uses `reply-reason`, the language service shall complete the request.
shall [x1: agent the person (constant), x3: thing `reply-reason` (parameter), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r47
From: i1229 r47.

```reading
When the person parses a requirement that uses `reply-reason` with the logical form, the language service shall return a logical form that holds a replied reason.
shall [x1: agent the person (constant), x3: thing `reply-reason` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: replied reason]
    in(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r49
From: i1230 r49.

```reading
While a requirement uses `response-request` and the response of the requirement has no parameter, when the person parses the requirement, the language service shall complete the request.
shall [x2: thing `response-request` (parameter), x5: agent the person (constant), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x3: response]
    use(subject: x1, object: x2)
    of(x3, x1)
    not [x4: parameter]
      of(x4, x3)
  when
    request(e1, language.parse, subject: x5, object: x1)
  response
    complete(e2, subject: x6, object: x7)
```

## r50
From: i1230 r50.

```reading
While a requirement uses `response-request` and the response of the requirement has no parameter, when the person parses the requirement with the logical form, the language service shall return a logical form that holds a response request.
shall [x2: thing `response-request` (parameter), x5: agent the person (constant), x6: service the language service (constant)]
  while [x1: requirement, x3: response]
    use(subject: x1, object: x2)
    of(x3, x1)
    not [x4: parameter]
      of(x4, x3)
  when
    request(e1, language.parse, subject: x5, object: x1)
    param(e1, logical form, on)
  response [x7: logical form, x8: response request]
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r51
Retires: r48. From: i1236 r51.

```reading
While a requirement uses `reply-reason` and the requirement has a replied reason that no operation outcome of the replied operation of the requirement has, if the person parses the requirement, then the language service shall refuse the request and name the replied reason.
shall [x2: thing `reply-reason` (parameter), x6: agent the person (constant), x7: service the language service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x3: replied reason]
    use(subject: x1, object: x2)
    not [x4: operation outcome, x5: replied operation]
      of(x5, x1)
      of(x4, x5)
      of(x3, x4)
    of(x3, x1)
  if
    request(e1, language.parse, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x3)
```

## r52
From: i1344 r52.

```reading
When the person parses a requirement that uses `rc-whose-and`, the language service shall complete the request.
shall [x1: agent the person (constant), x3: thing `rc-whose-and` (parameter), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
  response
    complete(e2, subject: x4, object: x5)
```

## r53
From: i1344 r53.

```reading
When the person parses a requirement that uses `rc-whose-and` with the logical form, the language service shall return a logical form that holds a fan-out that holds two restrictions.
shall [x1: agent the person (constant), x3: thing `rc-whose-and` (parameter), x4: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x5: logical form, x6: fan-out, x7: restriction, x8: restriction]
    in(x7, x6)
    distinct(x8, x7)
    in(x8, x6)
    in(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r54
From: b246 r54.

```reading
While a requirement uses `codes-list` and the trigger of the requirement repeats an option, if the person parses the requirement, then the language service shall refuse the request and name the option.
shall [x2: thing `codes-list` (parameter), x5: agent the person (constant), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x3: trigger, x4: option]
    use(subject: x1, object: x2)
    of(x3, x1)
    repeat(subject: x3, object: x4)
  if
    request(e1, language.parse, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r55
From: b295 r55.

```reading
If the person parses a requirement that uses `value-compare` and a term that has no value order, then the language service shall refuse the request and name the term and a noun phrase whose indefinite article agrees with the word of the noun phrase.
shall [x1: agent the person (constant), x3: thing `value-compare` (parameter), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  if [x2: requirement, x4: term]
    use(subject: x2, object: x3)
    not [x5: value order]
      of(x5, x4)
    use(subject: x2, object: x4)
    request(e1, language.parse, subject: x1, object: x2)
  response [x8: noun phrase, x9: indefinite article, x10: noun phrase, x11: word]
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
    of(x9, x8)
    of(x10, x4)
    of(x11, x10)
    agree#2(subject: x9, with: x11)
    name(e4, subject: x6, object: x8)
```

## r56
From: i1439 r56.

```reading
If the person parses a requirement that uses `ordered` and a code that the value order of a term does not hold, then the language service shall refuse the request and name the code and a noun phrase whose indefinite article agrees with the word of the noun phrase.
shall [x1: agent the person (constant), x3: thing `ordered` (constant), x7: service the language service (constant), x8: request "the request the trigger makes" (indexical)]
  if [x2: requirement, x4: code, x5: term, x6: value order]
    use(subject: x2, object: x3)
    of(x6, x5)
    not
      in(x4, x6)
    use(subject: x2, object: x4)
    request(e1, language.parse, subject: x1, object: x2)
  response [x9: noun phrase, x10: indefinite article, x11: noun phrase, x12: word]
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    of(x10, x9)
    of(x11, x5)
    of(x12, x11)
    agree#2(subject: x10, with: x12)
    name(e4, subject: x7, object: x9)
```

## r57
From: b259 r57.

```reading
If the person parses a requirement that uses `adjective-value`, a noun phrase and a term whose part of speech is `noun`, then the language service shall refuse the request and name a noun phrase that has the determiner of the noun phrase.
shall [x1: agent the person (constant), x3: thing `adjective-value` (parameter), x6: service the language service (constant), x7: request "the request the trigger makes" (indexical)]
  if [x2: requirement, x4: noun phrase, x5: term]
    use(subject: x2, object: x3)
    use(subject: x2, object: x4)
    part of speech(x5) = `noun`
    use(subject: x2, object: x5)
    request(e1, language.parse, subject: x1, object: x2)
  response [x8: noun phrase, x9: determiner]
    refuse(e2, subject: x6, object: x7)
    of(x9, x4)
    of(x9, x8)
    name(e3, subject: x6, object: x8)
```

## r58
From: i1701 r58.

```reading
While a model object inherits a relation, when the person parses a requirement that uses `of-relation`, the model object and the relation, the language service shall return one logical form of the requirement and complete the request.
shall [x3: agent the person (constant), x5: thing `of-relation` (parameter), x6: service the language service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: model object, x2: relation]
    inherit#2(subject: x1, object: x2)
  when [x4: requirement]
    use(subject: x4, object: x5)
    use(subject: x4, object: x1)
    use(subject: x4, object: x2)
    request(e1, language.parse, subject: x3, object: x4)
  response
    count exactly 1 [x7: logical form]
      of(x7, x4)
      scope
        return(e2, subject: x6, object: x7)
    complete(e3, subject: x6, object: x8)
```

## r59
From: i1807 r59.

```reading
When the person parses a requirement that uses `only` and `one` with the logical form, the language service shall return a logical form that uses `only` and return a count in the logical form.
shall [x1: agent the person (constant), x3: thing `only` (constant), x4: thing `one` (parameter), x5: service the language service (constant)]
  when [x2: requirement]
    use(subject: x2, object: x3)
    use(subject: x2, object: x4)
    request(e1, language.parse, subject: x1, object: x2)
    param(e1, logical form, on)
  response [x6: logical form, x7: count]
    use(subject: x6, object: x3)
    return(e2, subject: x5, object: x6)
    in(x7, x6)
    return(e3, subject: x5, object: x7)
```

## r60
From: b1099 r60.

```reading
While a prerequisite is not `delivered` and the prerequisite holds a term and an item has a dependency on the prerequisite, when the person previews a requirement that uses the term for the item with the logical form, the language service shall return one logical form of the requirement and complete the request.
shall [x5: agent the person (constant), x7: service the language service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: prerequisite, x2: term, x3: item, x4: dependency]
    not
      status(x1) = `delivered`
    in(x2, x1)
    on(x4, x1)
    of(x4, x3)
  when [x6: requirement]
    use(subject: x6, object: x2)
    request(e1, language.preview, subject: x5, object: x6, for: x3)
    param(e1, logical form, on)
  response
    count exactly 1 [x8: logical form]
      of(x8, x6)
      scope
        return(e2, subject: x7, object: x8)
    complete(e3, subject: x7, object: x9)
```

## r61
From: b1099 r61.

```reading
While an item is not `delivered` and the item holds a term and a dependency on the item exists and a prerequisite has the dependency and the prerequisite is not `delivered` and the prerequisite holds a requirement that uses the term and another item has a dependency on the prerequisite, when the person previews a requirement that uses the term for the item, the language service shall complete the request.
shall [x8: agent the person (constant), x10: service the language service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: term, x3: dependency, x4: prerequisite, x5: requirement, x6: item, x7: dependency]
    not
      status(x1) = `delivered`
    in(x2, x1)
    on(x3, x1)
    exists(x3)
    of(x3, x4)
    not
      status(x4) = `delivered`
    use(subject: x5, object: x2)
    in(x5, x4)
    distinct(x6, x4)
    on(x7, x4)
    of(x7, x6)
  when [x9: requirement]
    use(subject: x9, object: x2)
    request(e1, language.preview, subject: x8, object: x9, for: x6)
  response
    complete(e2, subject: x10, object: x11)
```

## r62
From: b1099 r62.

```reading
While a prerequisite is not `delivered` and the prerequisite holds a term and an item has a dependency on the prerequisite, when the person previews a requirement that uses the term for the item, the language service shall complete the request.
shall [x5: agent the person (constant), x7: service the language service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: prerequisite, x2: term, x3: item, x4: dependency]
    not
      status(x1) = `delivered`
    in(x2, x1)
    on(x4, x1)
    of(x4, x3)
  when [x6: requirement]
    use(subject: x6, object: x2)
    request(e1, language.preview, subject: x5, object: x6, for: x3)
  response
    complete(e2, subject: x7, object: x8)
```
