---
title: "Unit 5: Multimedia, spatial, and web databases"
sidebar_label: "Unit 5: Multimedia and Web Databases"
---

This unit stores pictures, sound, video, and map data. It also covers database access through a web application and XML data.

## Answer 5.1 Modeling and storing images and multimedia {#answer-5-1-modeling-and-storing-images-and-multimedia}

**Old question:** N23 7(a). Content search and formats are linked syllabus support.

### Meaning {#meaning}

Multimedia data includes images, sound, video, and other rich content. A multimedia database stores the content and information about it. Information about a file is called metadata. Examples are its title, type, size, owner, and capture time.

A normal fee row may hold a few numbers and words. A video can have millions of frames and a sound track. It needs more space and has time-related parts. Looking for an exact word differs from finding pictures that look alike.

### A simple model {#a-simple-model}

```text
Media record
 |-- media ID, title, owner, file type
 |-- width/height or running time
 |-- content or storage location
 |-- tags and access rules
 +-- search features
```

An image can have objects and regions inside it. A video has frames in time order, with sound that must stay in step. An audio record has samples, duration, and channels. A handwriting record may store a scanned image or pen strokes with time and position.

### Storage choices {#storage-choices}

| Choice | Good point | Cost or concern |
| --- | --- | --- |
| BLOB in database | Content and record can be managed together | Large objects increase database size and backup work |
| File or object storage plus database link | Large files can use a suitable storage service | File and database changes must stay in agreement |

BLOB means Binary Large Object: a large set of stored bytes. A file link alone is not the content. The system must handle missing files and clean up old files safely.

Compression reduces size. Lossless compression keeps the exact data. Lossy compression removes some detail for a smaller file. The choice depends on the use. A thumbnail is a small preview for quick display.

### Content-based retrieval {#content-based-retrieval}

Content-based retrieval means searching by features of the media itself. The system extracts features, stores them, compares a query's features with saved features, and ranks likely matches.

A color histogram counts pixels in color groups. For a ten-pixel teaching image, counts might be red 6, blue 3, green 1. Dividing by ten gives 0.6, 0.3, 0.1. These normalized counts help compare different image sizes.

Texture describes patterns such as smooth cloth or rough stone. Shape features describe outlines. A system may combine color, texture, and shape. A histogram loses position: two images can have the same colors in very different places. “Looks similar” is also not the same as “means the same thing”.

### Formats and delivery {#formats-and-delivery}

Common media formats include:

- **Images:** JPEG, PNG, GIF, and TIFF.
- **Audio:** WAV, MP3, and AAC.
- **Video:** MP4, MOV, and AVI.

A **container** holds streams and related details. A **codec** encodes a stream. MP4 is a container.

Delivery needs enough data transfer capacity. Seeking needs time-based access points. Search needs indexes. Private media needs access control.

Source: [eStudyHindi: Image, audio and video file formats](https://estudyhindi.com/2016/05/20/image-audio-video-file-formats-in-hindi/).

### Main challenges {#main-challenges}

Files are large. Formats differ. Search is often by similarity. Audio and video need timing. Backups can take long. Feature extraction costs work. A good design stores useful metadata, plans storage and compression, and tests search quality on real examples.

**For 10 to 15 marks:** Define multimedia and metadata. Draw the model. Compare storage choices with text data. Explain features, search steps, formats, timing, benefits, and problems.

## Answer 5.2 R-tree with a worked spatial search {#answer-5-2-r-tree-with-a-worked-spatial-search}

**Old question:** M24 7(b), together with k-d tree.

### Meaning {#meaning-1}

An R-tree is an index for spatial data, such as places, areas, and image regions. Spatial means related to position or space. The tree groups nearby objects inside bounding rectangles.

A minimum bounding rectangle, or MBR, is the smallest axis-aligned rectangle that encloses an object. Axis-aligned means its sides follow the coordinate axes. For an irregular park, the rectangle can contain empty areas outside the true park boundary.

### Tree structure {#tree-structure}

A leaf holds bounding rectangles and links to the actual objects. A non-leaf node holds rectangles that cover its child groups. All leaves are at the same depth in the usual R-tree. A node can have several children.

```text
                 Root
          /                  \
 Left group MBR          Right group MBR
     /      \                /       \
 Park A   School B       Hospital C  Shop D
```

R-tree bounding boxes help reject groups that cannot meet a search. Exact geometry tests can then check candidates. [PostGIS spatial index lesson](https://postgis.net/workshops/postgis-intro/indexing.html)

### Worked example {#worked-example}

Use a simple flat grid. Here the actual objects are rectangles too.

| Object | X range | Y range |
| --- | --- | --- |
| Park A | 1 to 3 | 1 to 3 |
| School B | 4 to 5 | 1 to 2 |
| Hospital C | 7 to 9 | 6 to 8 |
| Shop D | 8 to 10 | 2 to 4 |

A left group covers X 1–5 and Y 1–3. A right group covers X 7–10 and Y 2–8.

Search for objects intersecting query rectangle Q with X 1–3.5 and Y 1–3.5.

1. Q intersects the left group, so visit it.
2. Q does not meet the right group, because Q ends at X 3.5 while that group starts at X 7. Skip the entire right branch.
3. Test A: it intersects Q, so return A.
4. Test B: it starts at X 4, outside Q, so reject B.

The answer is A. For real irregular objects, first check rectangles, then test the true shapes. A rectangle match alone may be a false candidate.

### Insert and split {#insert-and-split}

To insert an object, find a suitable leaf group, often using small rectangle enlargement as a guide. Add its entry. If the node is full, split its entries into groups. Update parent rectangles. A root split can add a new level. Split rules vary between R-tree versions.

### Benefits and limits {#benefits-and-limits}

R-trees support area and overlap searches. They can index points as small bounding rectangles as well as larger shapes. They reduce the need to check every object.

Group rectangles can overlap. One query may need to visit several branches. Poor grouping or very large objects can weaken pruning. Exact shape checks still cost time. With many dimensions, the index may rule out fewer objects, so more checks are needed.

**For 10 to 15 marks:** Define R-tree and MBR. Draw its structure. Show the coordinate table and trace Q. Explain insertion, splitting, false candidates, uses, and limits. For the combined old question, share space with Answer 5.3.

## Answer 5.3 k-d tree with insertion and range search {#answer-5-3-k-d-tree-with-insertion-and-range-search}

**Old questions:** N23 8(b); M24 7(b).

### Meaning {#meaning-2}

A k-d tree stores points with k coordinates. A 2-d tree stores points with two coordinates, such as X and Y. It is a binary tree: each node has at most two children.

At the first level, compare X. At the next, compare Y. Then use X again. The comparison dimension repeats through the levels. This divides space into regions. [Princeton geometric search notes](https://algs4.cs.princeton.edu/92search/)

### Small example {#small-example}

Insert these points in order:

```text
(5,4), (2,3), (8,7), (1,6), (3,2), (7,5), (9,8)
```

Use smaller values on the left and larger-or-equal values on the right for the active coordinate. The points in this example have no ties at a decision.

```text
                    (5,4) compare X
                   /               \
        (2,3) compare Y        (8,7) compare Y
          /        \             /        \
       (3,2)     (1,6)        (7,5)     (9,8)
       next X    next X       next X    next X
```

### Insertion trace {#insertion-trace}

(2,3) has X below 5, so it goes left of the root. (8,7) has X above 5, so it goes right.

For (1,6), compare X with 5 and go left. Then compare Y with 3. Since 6 is greater, go right of (2,3). The left child of a node need not have a smaller X when that node compares Y.

For (3,2), go left of the root, then left of (2,3) because Y 2 is below 3. For (7,5), go right of the root, then left of (8,7) because Y 5 is below 7.

### Worked range search {#worked-range-search}

Find points with X between 0 and 4 and Y between 0 and 4, including the boundary.

At root (5,4), the whole right region has X at least 5. It cannot meet the query, so skip it. The root is outside too. Visit the left region.

Point (2,3) is inside. Its Y split is 3. The query reaches both below and above 3, so check both child regions. Point (3,2) is inside. Point (1,6) is outside because Y is too large.

The result is `(2,3)` and `(3,2)`.

### Nearest-point search {#nearest-point-search}

Visit the region likely to contain the closest point first. Keep the best distance found. Skip another region only if its nearest possible point is farther than the current best. Otherwise, search that region too. Looking at only one branch is not always correct.

### Benefits and limits {#benefits-and-limits-1}

k-d trees can speed point lookup, range search, and nearest-point search. Their space divisions are easy to draw in two dimensions.

Insertion order can make a basic tree unbalanced. A median-based build can improve balance. Many dimensions or badly shaped data can make pruning weak. The tree is usually more natural for points than for large overlapping map areas.

**For 10 to 15 marks:** Define k and the alternating rule. Build the exact tree. Trace insertion and the range result. Explain nearest search, uses, balance, and limits. For a short note, use the definition, tree, and range example.

## Answer 5.4 Spatial and topological relationships {#answer-5-4-spatial-and-topological-relationships}

**Old questions:** N23 7(b), M24 8(a).

### Meaning {#meaning-3}

Spatial relationships describe how objects are placed relative to each other. They include distance, direction, and shape links. A topological relationship describes connections and boundary links, such as touching, crossing, or being inside.

Topology focuses on links that can remain the same when a map is stretched smoothly without tearing or joining separate parts. Exact distance may change during that stretch, but a road crossing a river can still be a crossing.

### Main relations {#main-relations}

| Relation | Easy meaning | Example |
| --- | --- | --- |
| Disjoint | No shared point | Two separate parks |
| Intersects | At least one shared point | A road and a river share a point |
| Touches | Boundaries meet without the usual interior overlap | Two neighboring land plots share an edge |
| Within | One object lies inside another under the chosen boundary rules | A school point inside a city area |
| Contains | The reverse of within | A city contains the school point |
| Overlaps | Same-dimension objects partly share an area or length; neither fully contains the other | Two flood-zone areas partly cover each other |
| Crosses | Objects pass across each other in the defined spatial sense | A road passes through a river line |
| Equals | Both represent the same spatial point set | Two equivalent versions of a district boundary |

These names have exact geometry rules in real systems. For example, contains and covers treat some boundary cases differently. A point only on a polygon boundary is not “contained” by the usual strict point-in-polygon contains test; covers includes that boundary point. [PostGIS relationship lesson](https://postgis.net/workshops/postgis-intro/spatial_relationships.html)

### Metric and direction relations {#metric-and-direction-relations}

Metric relations use measurement: distance, length, or area. Direction relations include north of, south of, and left of. A school can be within a district, north of a lake, and two kilometers from a hospital at the same time. These relations answer different questions.

### Worked map example {#worked-map-example}

Let City be the square from (0,0) to (10,10). School S is at (2,3). School T is at (10,5). Park P is the square from (6,6) to (8,8).

S lies in the city's interior. T is on the city boundary. The city covers both points, but the standard contains test for points excludes T. P is inside the city. S is disjoint from P because the point is outside the park. These statements follow from the coordinates, not from how a map icon is drawn.

### How a spatial query works {#how-a-spatial-query-works}

Choose the object types: points, lines, or areas. Use the same coordinate system. Pick the exact relationship wanted. Use a spatial index to reduce candidates. Run the exact geometry test. Return the matching objects.

For distance, choose suitable units and a suitable measurement method. Treating longitude and latitude degrees as ordinary kilometer coordinates gives wrong distances.

### Uses and limits {#uses-and-limits}

GIS uses these relations to find schools within districts, roads crossing flood areas, and neighboring plots. Image systems can use them to describe one detected object beside or inside another.

Bad boundaries or mismatched coordinate systems cause wrong results. A bounding box overlap is not proof of true shape overlap. Exact relation choice matters, especially on boundaries.

**For 10 to 15 marks:** Define spatial and topological links. Explain the table, metric and direction relations, coordinate example, query steps, uses, and boundary limits.

## Answer 5.5 Geographic Information Systems (GIS) {#answer-5-5-geographic-information-systems-gis}

**Old questions:** N23 7(b), M24 8(b).

### Meaning {#meaning-4}

GIS means Geographic Information System. It stores, manages, studies, and displays data linked to places. It combines location with facts about that location.

A hospital record may hold its name, bed count, and services. Its spatial part records where it is. A GIS can answer both “Which hospitals have 20 free beds?” and “Which of these hospitals are within 5 km of this place?”

### Main parts {#main-parts}

```text
Data input -> Spatial database -> Analysis/query tools -> Map and report
                  ^
             People and rules
```

The system needs data, hardware, software, people, and methods. A spatial DBMS stores and queries location data. GIS adds tools for preparing data, analysis, map layers, and presentation.

### Two common data forms {#two-common-data-forms}

| Form | Meaning | Example |
| --- | --- | --- |
| Vector | Points, lines, and polygons | Hospitals, roads, city boundaries |
| Raster | A grid of cells, each with a value | Satellite image or height map |

A polygon is a closed area shape. A cell in a height raster can store ground height. A map layer is one group of related data, such as roads or schools. Layers need compatible location references so they line up correctly.

### Worked example: find a nearby hospital {#worked-example-find-a-nearby-hospital}

Use a small flat teaching map where each coordinate unit is 1 km. The incident is at (0,0). Hospital A is at (3,4) and B at (6,8).

```text
Distance to A = sqrt(3² + 4²) = sqrt(25) = 5 km
Distance to B = sqrt(6² + 8²) = sqrt(100) = 10 km
```

For “within 6 km”, A matches and B does not. This measures straight-line distance on this flat map. Road travel distance may be longer. It is not a direct formula for longitude and latitude in degrees.

Now add service data. If A has no emergency unit, a medical-service filter may reject it even though it is closer. Location and ordinary attributes must be checked together.

### Useful GIS operations {#useful-gis-operations}

A buffer makes an area within a stated distance of a feature. A spatial join combines records by a location relationship, such as placing each school in a district. Overlay combines layers to study shared areas, such as houses inside a flood zone. A route search uses a road network and its travel rules.

Spatial indexes, including R-tree-based indexes, help find candidates. Exact shape or distance checks finish the query.

### Uses and limits {#uses-and-limits-1}

GIS helps city planning, transport, farming, disaster response, and land records. It can show patterns that are hard to see in tables alone.

Results depend on data quality and date. An old road map may show a closed route as open. Wrong coordinates or units can move a place far away. A clear map should show its scale, legend, and relevant data date.

**For 10 to 15 marks:** Define GIS. Draw the system path. Explain vector, raster, and layers. Work the hospital distances. Describe buffer, join, overlay, routing, uses, and limits.

## Answer 5.6 XML databases and database access through the web {#answer-5-6-xml-databases-and-database-access-through-the-web}

**Old question:** M24 7(a). The paper places it near transaction processing, but the syllabus places it in Unit 5.

### XML meaning {#xml-meaning}

XML is a text format that gives data named tags and a tree structure. It can represent nested data with repeated parts. A tag names a part. An attribute adds a value to a tag.

```xml
<college>
  <student id="1">
    <name>Asha</name>
    <course>MCA</course>
  </student>
  <student id="2">
    <name>Ravi</name>
    <course>MBA</course>
  </student>
</college>
```

`college` is the root. It has two student children. Each student has a name and course. The student ID is an attribute. XML tags say what a value represents; they do not by themselves prove that the value is correct.

### XML database choices {#xml-database-choices}

A native XML database stores and queries XML using its document structure. An XML-enabled relational database stores XML in a column or maps parts into table rows. Both designs may offer XML query tools. Their exact indexing and storage methods vary.

| Point | XML document view | Table view |
| --- | --- | --- |
| Main shape | Tree of nested elements | Rows and columns |
| Good fit | Documents with nested or changing parts | Regular records and joins |
| Access | Paths and XML queries | SQL queries |

A schema describes allowed structure and types. An XML document is well-formed if its syntax is correct, such as properly nested tags. Validity is a further check against a stated schema or document rule set.

### Searching XML {#searching-xml}

XPath selects parts using paths. For the document above:

```text
/college/student[course='MCA']/name
```

This selects the name element for Asha. XQuery can filter, combine, and build XML results. It is a W3C query language for XML-related data. [W3C XQuery documents](https://www.w3.org/XML/Query/)

### Web access path {#web-access-path}

```text
Browser -> Web server -> Application code -> Database
Browser <- Response   <- Result handling  <- Result
```

The browser sends a request, for example to view student 1. The web server receives it. Application code checks the request and the user's access. It sends a database query with values passed as parameters. The database returns data. The application turns it into a web page or an XML response.

An “XML web server” is not one mandatory special server type. In this context, explain a web server and application that accept or return XML and connect to a database.

### Transactions and errors {#transactions-and-errors}

If a request changes several linked records, the application should use a transaction suited to the task. Commit only after all required checks succeed. Roll back incomplete work on failure. Return a clear success or error result. A lost response can cause a repeated request, so important writes need a stable request ID or another duplicate-handling rule.

### Benefits and limits {#benefits-and-limits-2}

XML carries named, nested data between systems. Web access lets users work through a browser. XML can be verbose, meaning tags add many extra bytes. Path queries need suitable indexes. Bad input, incorrect access checks, and partial multi-step changes still need careful handling.

**For 10 to 15 marks:** Define XML. Draw its tree or show the document. Compare storage choices. Explain XPath, XQuery, the web path, transaction handling, benefits, and limits.
