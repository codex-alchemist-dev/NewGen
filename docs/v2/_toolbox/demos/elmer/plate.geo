// 40 x 40 mm plate, 10 x 10 mm hot spot in the middle (body 2)
SetFactory("OpenCASCADE");
Rectangle(1) = {0, 0, 0, 0.04, 0.04};
Rectangle(2) = {0.015, 0.015, 0, 0.01, 0.01};
BooleanFragments{ Surface{1}; Delete; }{ Surface{2}; Delete; }
Physical Surface("plate") = {3};
Physical Surface("die") = {2};
Physical Curve("edges") = {5, 6, 7, 8};
Mesh.CharacteristicLengthMax = 0.001;
