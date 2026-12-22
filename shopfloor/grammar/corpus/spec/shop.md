# shop: every live line with its intended reading

## r1
From: b576 r1.

```reading
When the person entrusts a bounded context with an id, the shop service shall keep the bounded context in the shop and complete the request.
shall [x1: agent the person (constant), x4: service the shop service (constant), x5: shop "the shop the request is made in" (indexical), x6: request "the request the trigger makes" (indexical)]
  when [x2: bounded context, x3: id]
    request(e1, shop.keep, subject: x1, object: x2)
    param(e1, id, x3)
  response
    in(x2, x5)
    keep(e2, subject: x4, object: x2)
    complete(e3, subject: x4, object: x6)
```

## r4
From: b576 r4.

```reading
When the person lists the shop, the shop service shall return every bounded context that is in the shop.
shall [x1: agent the person (constant), x2: shop "the shop the request is made in" (indexical), x3: service the shop service (constant)]
  when
    request(e1, shop.list, subject: x1, object: x2)
  response
    every [x4: bounded context]
      in(x4, x2)
      scope
        return(e2, subject: x3, object: x4)
```

## r5
From: b576 r5.

```reading
While no bounded context is in the shop, when the person lists the shop, the shop service shall return this bounded context.
shall [x2: shop "the shop the request is made in" (indexical), x3: agent the person (constant), x4: service the shop service (constant), x5: bounded context "the bounded context the request is made in" (indexical)]
  while
    not [x1: bounded context]
      in(x1, x2)
  when
    request(e1, shop.list, subject: x3, object: x2)
  response
    return(e2, subject: x4, object: x5)
```

## r6
Retires: r2. From: b666 r6.

```reading
While the product of the shop has an id, if the person entrusts a bounded context with another id that the id does not cover, then the shop service shall refuse the request and name the id.
shall [x1: shop "the shop the request is made in" (indexical), x4: agent the person (constant), x7: service the shop service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: product, x3: id]
    of(x2, x1)
    of(x3, x2)
  if [x5: bounded context, x6: id]
    distinct(x6, x3)
    not
      cover(subject: x3, object: x6)
    request(e1, shop.keep, subject: x4, object: x5)
    param(e1, id, x6)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x6)
```

## r7
From: b650 r7.

```reading
If the person entrusts a bounded context with an id that does not conform to the context id form, then the shop service shall refuse the request and name the id.
shall [x1: agent the person (constant), x4: artifact the context id form (constant), x5: service the shop service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: bounded context, x3: id]
    not
      conforms(x3, x4)
    request(e1, shop.keep, subject: x1, object: x2)
    param(e1, id, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r8
From: b866 r8.

```reading
While a bounded context whose id does not conform to the context id form is in the shop, if the person inspects the shop, then the shop service shall fail the check and name the id.
shall [x3: artifact the context id form (constant), x4: shop "the shop the request is made in" (indexical), x5: agent the person (constant), x6: service the shop service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: bounded context, x2: id]
    of(x2, x1)
    not
      conforms(x2, x3)
    in(x1, x4)
  if
    request(e1, shop.inspect, subject: x5, object: x4)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r9
From: b866 r9.

```reading
While this repository has no plugin version file, if the person inspects the shop, then the shop service shall fail the check and name this repository.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x4: shop "the shop the request is made in" (indexical), x5: service the shop service (constant), x6: check "the check the trigger makes" (indexical)]
  while
    not [x2: plugin version file]
      of(x2, x1)
  if
    request(e1, shop.inspect, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r10
From: b866 r10.

```reading
While a plugin version file of this repository holds no version, if the person inspects the shop, then the shop service shall fail the check and name the plugin version file.
shall [x2: repository "the repository the request is made in" (indexical), x4: agent the person (constant), x5: shop "the shop the request is made in" (indexical), x6: service the shop service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: plugin version file]
    of(x1, x2)
    not [x3: version]
      in(x3, x1)
  if
    request(e1, shop.inspect, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
```

## r11
From: b866 r11.

```reading
While a bounded context whose id conforms to the context id form is in the shop and this repository has a plugin version file that holds a version, when the person inspects the shop, the shop service shall complete the request.
shall [x3: artifact the context id form (constant), x4: shop "the shop the request is made in" (indexical), x5: repository "the repository the request is made in" (indexical), x8: agent the person (constant), x9: service the shop service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: bounded context, x2: id, x6: plugin version file, x7: version]
    of(x2, x1)
    conforms(x2, x3)
    in(x1, x4)
    in(x7, x6)
    of(x6, x5)
  when
    request(e1, shop.inspect, subject: x8, object: x4)
  response
    complete(e2, subject: x9, object: x10)
```

## r12
From: b866 r12.

```reading
While no bounded context is in the shop, if the person inspects the shop, then the shop service shall fail the check and name the context configuration.
shall [x2: shop "the shop the request is made in" (indexical), x3: agent the person (constant), x4: service the shop service (constant), x5: check "the check the trigger makes" (indexical), x6: file the context configuration (constant)]
  while
    not [x1: bounded context]
      in(x1, x2)
  if
    request(e1, shop.inspect, subject: x3, object: x2)
  response
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x6)
```

## r13
From: b990 r13.

```reading
While the context configuration does not conform to the context configuration form, if the person inspects the shop, then the shop service shall fail the check and name the context configuration.
shall [x1: file the context configuration (constant), x2: artifact the context configuration form (constant), x3: agent the person (constant), x4: shop "the shop the request is made in" (indexical), x5: service the shop service (constant), x6: check "the check the trigger makes" (indexical)]
  while
    not
      conforms(x1, x2)
  if
    request(e1, shop.inspect, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r14
From: b1021 r14.

```reading
While a context folder holds a layout file that has a spec folder, when the person locates the context folder, the shop service shall return the spec folder of the layout file.
shall [x4: agent the person (constant), x5: service the shop service (constant)]
  while [x1: context folder, x2: layout file, x3: spec folder]
    of(x3, x2)
    in(x2, x1)
  when
    request(e1, shop.locate, subject: x4, object: x1)
  response [x6: spec folder]
    of(x6, x2)
    return(e2, subject: x5, object: x6)
```

## r15
From: b1021 r15.

```reading
While a context folder holds no layout file, when the person locates the context folder, the shop service shall return the default layout.
shall [x3: agent the person (constant), x4: service the shop service (constant), x5: text the default layout (constant)]
  while [x1: context folder]
    not [x2: layout file]
      in(x2, x1)
  when
    request(e1, shop.locate, subject: x3, object: x1)
  response
    return(e2, subject: x4, object: x5)
```

## r16
From: b1021 r16.

```reading
While a context folder holds a layout file that does not conform to the layout file form, if the person locates the context folder, then the shop service shall refuse the request and name the layout file.
shall [x3: artifact the layout file form (constant), x4: agent the person (constant), x5: service the shop service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: context folder, x2: layout file]
    not
      conforms(x2, x3)
    in(x2, x1)
  if
    request(e1, shop.locate, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r17
From: b1030 r17.

```reading
While a context folder holds this repository and this repository holds no index file and this repository holds no layout file, when the person locates the context folder of this repository, the shop service shall return the default layout.
shall [x2: repository "the repository the request is made in" (indexical), x5: agent the person (constant), x7: service the shop service (constant), x8: text the default layout (constant)]
  while [x1: context folder]
    in(x2, x1)
    not [x3: index file]
      in(x3, x2)
    not [x4: layout file]
      in(x4, x2)
  when [x6: context folder]
    of(x6, x2)
    request(e1, shop.locate, subject: x5, object: x6)
  response
    return(e2, subject: x7, object: x8)
```

## r18
From: b1011 r18.

```reading
While a shop folder holds a shop file that holds a context folder, when the person locates the contexts of the shop folder, the shop service shall return every context folder that the shop file holds.
shall [x4: agent the person (constant), x5: service the shop service (constant)]
  while [x1: shop folder, x2: shop file, x3: context folder]
    in(x3, x2)
    in(x2, x1)
  when
    request(e1, shop.locate contexts, subject: x4, the contexts of: x1)
  response
    every [x6: context folder]
      in(x6, x2)
      scope
        return(e2, subject: x5, object: x6)
```

## r19
From: b1011 r19.

```reading
While a shop folder holds no shop file that holds a context folder, when the person locates the contexts of the shop folder, the shop service shall return the shop folder.
shall [x4: agent the person (constant), x5: service the shop service (constant)]
  while [x1: shop folder]
    not [x2: shop file, x3: context folder]
      in(x3, x2)
      in(x2, x1)
  when
    request(e1, shop.locate contexts, subject: x4, the contexts of: x1)
  response
    return(e2, subject: x5, object: x1)
```

## r20
From: b1011 r20.

```reading
While a shop folder holds a shop file that holds a context folder and the shop folder holds no index file and the shop folder holds no layout file, if the person locates the shop folder, then the shop service shall refuse the request and name the shop file.
shall [x6: agent the person (constant), x7: service the shop service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: shop folder, x2: shop file, x3: context folder]
    in(x3, x2)
    in(x2, x1)
    not [x4: index file]
      in(x4, x1)
    not [x5: layout file]
      in(x5, x1)
  if
    request(e1, shop.locate, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r22
From: b1048 r22.

```reading
If the person entrusts a bounded context with an id and a project folder that no shop folder holds, then the shop service shall refuse the request and name the project folder.
shall [x1: agent the person (constant), x6: service the shop service (constant), x7: request "the request the trigger makes" (indexical)]
  if [x2: bounded context, x3: id, x4: project folder]
    not [x5: shop folder]
      in(x4, x5)
    request(e1, shop.keep, subject: x1, object: x2)
    param(e1, id, x3)
    param(e1, project folder, x4)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r23
From: i1224 r23.

```reading
While a settings file holds an agent role and the agent model of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.
shall [x4: artifact the delivery settings form (constant), x5: agent the person (constant), x6: shop "the shop the request is made in" (indexical), x7: service the shop service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: settings file, x2: agent role, x3: agent model]
    in(x2, x1)
    of(x3, x2)
    not
      conforms(x3, x4)
  if
    request(e1, shop.inspect, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r24
From: i1450 r24.

```reading
When the person runs a plugin tool with a context folder, the shop service shall locate the context folder and complete the request.
shall [x1: agent the person (constant), x4: service the shop service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: plugin tool, x3: context folder]
    request(e1, shop.run, subject: x1, object: x2)
    param(e1, context folder, x3)
  response
    request(e2, shop.locate, subject: x4, object: x3)
    complete(e3, subject: x4, object: x5)
```

## r25
From: i1459 r25.

```reading
While a settings file holds an agent role and the agent effort of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.
shall [x4: artifact the delivery settings form (constant), x5: agent the person (constant), x6: shop "the shop the request is made in" (indexical), x7: service the shop service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: settings file, x2: agent role, x3: agent effort]
    in(x2, x1)
    of(x3, x2)
    not
      conforms(x3, x4)
  if
    request(e1, shop.inspect, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r26
From: i1459 r26.

```reading
While a settings file holds an agent role and the plugin agent of the agent role does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the agent role.
shall [x4: artifact the delivery settings form (constant), x5: agent the person (constant), x6: shop "the shop the request is made in" (indexical), x7: service the shop service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: settings file, x2: agent role, x3: plugin agent]
    in(x2, x1)
    of(x3, x2)
    not
      conforms(x3, x4)
  if
    request(e1, shop.inspect, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r27
From: i1459 r27.

```reading
While a settings file holds a node setting and the node setting does not conform to the delivery settings form, if the person inspects the shop, then the shop service shall fail the check and name the node setting.
shall [x3: artifact the delivery settings form (constant), x4: agent the person (constant), x5: shop "the shop the request is made in" (indexical), x6: service the shop service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: settings file, x2: node setting]
    in(x2, x1)
    not
      conforms(x2, x3)
  if
    request(e1, shop.inspect, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r29
Retires: r21. From: i1652 r29.

```reading
When the person entrusts a bounded context with an id and a project folder, the shop service shall keep the bounded context in the shop, keep a shop file that holds the project folder, keep a context scaffold in the project folder, keep a layout file in the project folder, keep a shop directory in the project folder, keep a pytest configuration in the project folder and complete the request.
shall [x1: agent the person (constant), x5: service the shop service (constant), x6: shop "the shop the request is made in" (indexical), x12: request "the request the trigger makes" (indexical)]
  when [x2: bounded context, x3: id, x4: project folder]
    request(e1, shop.keep, subject: x1, object: x2)
    param(e1, id, x3)
    param(e1, project folder, x4)
  response [x7: shop file, x8: context scaffold, x9: layout file, x10: shop directory, x11: pytest configuration]
    in(x2, x6)
    keep(e2, subject: x5, object: x2)
    in(x4, x7)
    keep(e3, subject: x5, object: x7)
    in(x8, x4)
    keep(e4, subject: x5, object: x8)
    in(x9, x4)
    keep(e5, subject: x5, object: x9)
    in(x10, x4)
    keep(e6, subject: x5, object: x10)
    in(x11, x4)
    keep(e7, subject: x5, object: x11)
    complete(e8, subject: x5, object: x12)
```

## r30
From: i1652 r30.

```reading
When the person entrusts a bounded context with an id and a project folder and a context purpose, the shop service shall keep an index file in the project folder that has the context purpose and complete the request.
shall [x1: agent the person (constant), x6: service the shop service (constant), x8: request "the request the trigger makes" (indexical)]
  when [x2: bounded context, x3: id, x4: project folder, x5: context purpose]
    request(e1, shop.keep, subject: x1, object: x2)
    param(e1, id, x3)
    param(e1, project folder, x4)
    param(e1, context purpose, x5)
  response [x7: index file]
    in(x7, x4)
    of(x5, x7)
    keep(e2, subject: x6, object: x7)
    complete(e3, subject: x6, object: x8)
```

## r31
Retires: r3. From: i1652 r31.

```reading
While a bounded context that has an id is in the shop, if the person entrusts a bounded context with the id and without a project folder, then the shop service shall refuse the request and name the id.
shall [x3: shop "the shop the request is made in" (indexical), x4: agent the person (constant), x6: service the shop service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: bounded context, x2: id]
    of(x2, x1)
    in(x1, x3)
  if [x5: bounded context]
    request(e1, shop.keep, subject: x4, object: x5)
    param(e1, id, x2)
    noparam(e1, project folder)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r32
From: i1652 r32.

```reading
While a bounded context that has an id is in the shop and a shop file holds a project folder, when the person entrusts a bounded context with the id and the project folder, the shop service shall keep a context scaffold in the project folder and complete the request.
shall [x3: shop "the shop the request is made in" (indexical), x6: agent the person (constant), x8: service the shop service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: bounded context, x2: id, x4: shop file, x5: project folder]
    of(x2, x1)
    in(x1, x3)
    in(x5, x4)
  when [x7: bounded context]
    request(e1, shop.keep, subject: x6, object: x7)
    param(e1, id, x2)
    param(e1, project folder, x5)
  response [x9: context scaffold]
    in(x9, x5)
    keep(e2, subject: x8, object: x9)
    complete(e3, subject: x8, object: x10)
```

## r33
From: i1658 r33.

```reading
While this repository has a shop directory that holds a settings file and the shop directory holds a scratch folder, when the person locates the context folder of this repository, the shop service shall return the backlog, the settings file, the plugin version file of this repository and the scratch folder.
shall [x1: repository "the repository the request is made in" (indexical), x5: agent the person (constant), x7: service the shop service (constant), x8: backlog "the backlog of this bounded context" (indexical)]
  while [x2: shop directory, x3: settings file, x4: scratch folder]
    in(x3, x2)
    of(x2, x1)
    in(x4, x2)
  when [x6: context folder]
    of(x6, x1)
    request(e1, shop.locate, subject: x5, object: x6)
  response [x9: plugin version file]
    return(e2, subject: x7, object: x8)
    return(e3, subject: x7, object: x3)
    of(x9, x1)
    return(e4, subject: x7, object: x9)
    return(e5, subject: x7, object: x4)
```

## r34
From: i1868 r34.

```reading
While a plugin tool has a context folder, when the person runs the plugin tool without a context folder, the shop service shall locate the context folder of the plugin tool and complete the request.
shall [x3: agent the person (constant), x4: service the shop service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: plugin tool, x2: context folder]
    of(x2, x1)
  when
    request(e1, shop.run, subject: x3, object: x1)
    noparam(e1, context folder)
  response [x5: context folder]
    of(x5, x1)
    request(e2, shop.locate, subject: x4, object: x5)
    complete(e3, subject: x4, object: x6)
```

## r35
From: i1868 r35.

```reading
While a plugin tool has a context folder, if the person runs the plugin tool with another context folder, then the shop service shall refuse the request and name the context folder and the context folder of the plugin tool.
shall [x3: agent the person (constant), x5: service the shop service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: plugin tool, x2: context folder]
    of(x2, x1)
  if [x4: context folder]
    distinct(x4, x2)
    request(e1, shop.run, subject: x3, object: x1)
    param(e1, context folder, x4)
  response [x7: context folder]
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x4)
    of(x7, x1)
    name(e4, subject: x5, object: x7)
```
