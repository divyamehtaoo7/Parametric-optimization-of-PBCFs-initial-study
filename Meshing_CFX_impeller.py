
#Named Selections
#Shroud
ns= Model.AddNamedSelection()
ns.Name='Shroud'
ns.Location
selinfo= ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
selinfo.Ids= [555, 556, 554, 559]
ns.Location=selinfo

#Inlet_Rotor
ns1= Model.AddNamedSelection()
selinfo1= ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
selinfo1.Ids= [557, 560]
ns1.Name='Inlet_Rotor'
ns1.Location
ns1.Location=selinfo1

#Outlet_Rotor
ns2= Model.AddNamedSelection()
selinfo2= ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
selinfo2.Ids= [558]
ns2.Name='Outlet_Rotor'
ns2.Location
ns2.Location=selinfo2

#Hub
ns3= Model.AddNamedSelection()
selinfo3= ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
selinfo3.Ids= [615, 552, 640, 561, 614, 621, 637, 638, 553, 639]
ns3.Name='Hub'
ns3.Location
ns3.Location=selinfo3

#Blades
ns4= Model.AddNamedSelection()
selinfo4= ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
selinfo4.Ids= [562, 563, 564, 565, 566, 567, 568, 569, 570, 571, 572, 573, 574, 575, 576, 577, 578, 579, 580, 581, 582, 583, 584, 585, 586, 587, 588, 589, 590, 591, 592, 593, 594, 595, 596, 597, 598, 599, 600, 601, 602, 603, 604, 605, 606, 607, 608, 609, 610, 611, 612, 613, 616, 617, 618, 619, 620, 622, 623, 624, 625, 626, 627, 628, 629, 630, 631, 632, 633, 634, 635, 636, 641, 642, 643, 644, 645, 646, 647, 648, 649, 650, 651, 652, 653, 654, 655, 656, 657, 658, 659, 660, 661, 662, 663, 664, 665, 666, 667, 668, 669, 670, 671, 672, 673, 674, 675, 676, 677, 678, 679, 680, 681, 682, 683, 684, 685, 686, 687, 688, 689, 690, 691, 692, 693, 694, 695, 696, 697, 698, 699, 700, 701, 702, 703, 704, 705, 706, 707, 708, 709, 710, 711, 712, 713, 714, 715, 716, 717, 718, 719]
ns4.Name='Blades'
ns4.Location
ns4.Location=selinfo4


#MESHING
mesh=Model.Mesh
mesh.PhysicsPreference=MeshPhysicsPreferenceType.CFD
mesh.SolverPreference=MeshSolverPreferenceType.CFX
mesh.ElementSize=Quantity(65, 'mm')

#adding method
method= mesh.AddAutomaticMethod()
body= ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
body.Ids= [788]
method.Location=body
method.Method=MethodType.CFXMesh

#generating mesh
mesh.GenerateMesh()

#variable to check whether meshing is successful
mesh.ObjectState== ObjectState.Solved