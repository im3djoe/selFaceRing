##--------------------------------------------------------------------------
## ScriptName : selFaceRing
## Contents   : select face ring with direction of long/short edge
## Author     : Joe Wu
## URL        : http://im3djoe.com
## Since      : 2024/09
## Version    : 1.0  First version for public test
## Install    : copy and paste entire code to a pyhotn script editor run it.
##              drag entire code to shelf to make a button.
##--------------------------------------------------------------------------

import maya.cmds as mc
import math

def selFaceRingUI():
    if mc.window("selFaceRingUI", exists = True):
        mc.deleteUI("selFaceRingUI")
    selFaceRingUI = mc.window("selFaceRingUI", w=170, s = 0 ,mxb = False,mnb = False)
    mc.columnLayout(adjustableColumn=True)
    mc.text(l ='')
    mc.rowColumnLayout(nc=4 ,cw=[(1,15),(2,60),(3,5),(4,65)])
    mc.text(l ='')
    mc.button(label="long", command='selFaceRing("long")')
    mc.text(l ='')
    mc.button(label="short", command='selFaceRing("short")')
    mc.text(l ='')
    mc.showWindow(selFaceRingUI)
    global selecteFaceForRing 
    selecteFaceForRing = ''


def selFaceRing(side):
    selectAllFace = mc.ls(sl=1,fl=1)
    collectFaceRing = []
    for s in selectAllFace:
        selected_faces = s
        edges = mc.polyListComponentConversion(selected_faces, te=True)
        edges = mc.ls(edges, fl=True)
        getEdge = ''
        if side == 'short':
            shortest_length = float('inf')
            for edge in edges:
                vertices = mc.ls(mc.polyListComponentConversion(edge, tv=True), fl=True)
                pos1 = mc.pointPosition(vertices[0], w=True)
                pos2 = mc.pointPosition(vertices[1], w=True)
                distance_between = math.sqrt(((pos1[0] - pos2[0])**2) + ((pos1[1] - pos2[1])**2) + ((pos1[2] - pos2[2])**2))
                if distance_between < shortest_length:
                    shortest_length = distance_between
                    getEdge = edge
        else:
            longest_length = 0 
            for edge in edges:
                vertices = mc.ls(mc.polyListComponentConversion(edge, tv=True), fl=True)
                pos1 = mc.pointPosition(vertices[0], w=True)
                pos2 = mc.pointPosition(vertices[1], w=True)
                distance_between = math.sqrt(((pos1[0] - pos2[0])**2) + ((pos1[1] - pos2[1])**2) + ((pos1[2] - pos2[2])**2))
                if distance_between > longest_length:
                    longest_length = distance_between
                    getEdge = edge
            
        if getEdge:
            mc.select(getEdge, r=True)
            mc.SelectEdgeRingSp()
            mc.ConvertSelectionToFaces()
            currentFaceRing = mc.ls(sl=1,fl=1)
            collectFaceRing = collectFaceRing + currentFaceRing
    if collectFaceRing:
        mc.select(collectFaceRing)
selFaceRingUI()
#selFaceRing('short')
#selFaceRing('long')
#mc.GrowPolygonSelectionRegion()