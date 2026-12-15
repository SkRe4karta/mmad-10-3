"""ММАД 10.3. Python 3.10+, стандартная библиотека. python model.py"""
import io,csv,json,math,statistics as st
from pathlib import Path
root=Path(__file__).resolve().parent
items=[]
with io.StringIO('Tool Type,Loans,Completed Loans,Total Days Out,Avg Loan Length\nTools,148,148,1167,7.89\nHand Tools,288,288,2106,7.32\nPower Tools,90,90,653,7.26\nShovels & Digging,9,9,57,6.34\nAxes,239,239,2117,8.86\nSaws,40,40,272,6.8\nWrenches,15,15,92,6.14\nMeasuring & Layout Tools,10,10,51,5.1\nScrapers,20,20,129,6.45\nPlanes,40,40,246,6.15\nChisels & Gouges,13,13,94,7.24\nDrills,95,95,964,10.15\n"Bits, Drivers and Accessories",12,12,63,5.25\nHammers & Mallets,69,69,741,10.74\nLadders,28,28,391,13.97\n"Pliers, Cutters, and Snips",132,132,937,7.1\nBuckets,39,39,299,7.67\nBrushes and Rollers,141,141,1287,9.13\nSanders,51,51,542,10.63\nStrippers,3,3,21,7\nCrimpers,8,8,55,6.88\nCorded & Plug-in,60,60,331,5.52\nCordless Drills,143,143,1349,9.44\nCordless Trimmers,390,390,2595,6.66\nCordless Saws,3,3,23,7.67\nPower Drills,11,11,58,5.28\nPower Saws,10,10,73,7.3\nSpade Shovel,290,289,1869,6.47\nSquare Shovel,289,289,2150,7.44\nStep Ladders,94,94,751,7.99\nTrimmers,3,3,20,6.67\nMetal Garden Rake,531,531,4594,8.66\nWooden Leaf Rake,63,63,1813,28.78\nExtension Cords,602,602,3954,6.57\nChainsaws,159,159,970,6.11\nElectric Chippers,23,23,180,7.83\nWeeders,115,115,997,8.67\nHoes,249,248,1763,7.11\nPush Brooms,114,114,888,7.79\nCircular Saws,99,98,809,8.26\nWorm Drive Circular Saws,64,64,685,10.71\nGrinders,18,18,131,7.28\nLevels,94,94,1029,10.95\nTape Measures,35,35,476,13.6\nSaw Horses,63,63,382,6.07\nBuffers,24,24,343,14.3\nSlip Joint Pliers,7,7,54,7.72\nDrywall Tool Sets,8,8,49,6.13\nScroller Power Saws,9,9,47,5.23\nSharp Bristle Brushes,16,15,103,6.87\nPost Hole Digger,126,126,951,7.55\nSanders & Planers,62,62,530,8.55\nRandom Orbit Sander,261,261,2936,11.25\nFinishing Power Sanders,3,3,17,5.67\nBelt Sanders,34,34,180,5.3\nTorque Wrench,18,18,124,6.89\nTap and Die,12,12,86,7.17\nHand Shovel,155,155,1061,6.85\nPitchfork,5,5,30,6\nHand Truck,58,58,360,6.21\nStaple Guns,18,18,137,7.62\nC-Clamps,10,10,63,6.3\nTin Snips,4,4,35,8.75\nTube Cutters,19,19,146,7.69\nPipe Cutters,8,8,60,7.5\nRubber Mallets,45,45,372,8.27\nCrowbars,27,27,148,5.49\nLawn Mower,129,129,1240,9.62\nShears,163,162,1440,8.89\nReciprocating Saw,133,133,698,5.25\nNotched Trowel,26,26,194,7.47\nChalklines,33,33,191,5.79\nPipe Wrenches,41,41,281,6.86\nCaulk Guns,22,22,136,6.19\nConduit Benders,9,9,52,5.78\nSocket Sets,8,8,58,7.25\nCrow Bar with Chisel Ends,1,1,7,7\nLoppers,206,206,2427,11.79\nWire Cutters,14,14,87,6.22\nNeedle Nose Pliers,10,9,55,6.12\nSquares,91,91,597,6.57\nHand Miter Saws,4,3,11,3.67\nRivet Tools,2,2,14,7\nCordless Circular Saw,3,3,19,6.34\nHatchet,25,25,151,6.04\nBow Saws,6,6,39,6.5\nSledgehammers,76,76,513,6.75\nWet-Dry Vac,44,44,239,5.44\nPaint Sprayer,21,21,142,6.77\nCorded Miter Saws,111,111,1142,10.29\nJig Saws,92,92,788,8.57\nRulers,37,37,226,6.11\nStud finder,70,70,725,10.36\nHack Saws,14,14,83,5.93\nDollies,62,61,427,7\nFiles,23,23,169,7.35\nRouters,26,26,182,7\nLawn Care (other),44,44,275,6.25\nCultivators,90,90,576,6.4\nCoping Saw,1,1,7,7\nPressure Washers,127,127,929,7.32\nMultimeters,8,8,47,5.88\nHand Axe,33,33,230,6.97\nSmoothing Brush,1,1,5,5\nChargers,103,103,723,7.02\nCement Chisel,9,9,102,11.34\nCold Chisel,5,5,29,5.8\nWood Chisel,87,87,610,7.02\nCorner Clamp,26,26,167,6.43\nQuick Grip Clamp,179,179,1169,6.54\nWood Clamp,15,15,110,7.34\nExtension Ladder,61,61,411,6.74\nElectric Leaf Blower,225,225,2280,10.14\nMaul,17,17,120,7.06\nTrowel,97,96,696,7.25\nBrick Trowel,29,29,222,7.66\nCorner Trowel,2,2,14,7\nPaint Roller Frame,113,113,690,6.11\nBall Peen Hammers,9,9,93,10.34\nClaw Hammers,51,51,328,6.44\nElectric Hedge Trimmers,294,294,1903,6.48\nElectric Lawn Edger,81,81,433,5.35\nElectric String Trimmer,107,107,887,8.29\nPutty Knife,28,27,173,6.41\nUtility Knives,18,18,143,7.95\nLineman Plier,7,7,50,7.15\nPower Drill 1/2in,80,80,739,9.24\nPower Drill 3/8in,18,18,160,8.89\nHammer Drills,57,57,337,5.92\nTable Saws,110,110,815,7.41\nWet Tile Saws,45,45,457,10.16\nHand Pruner,55,55,2428,44.15\nPruning Saw,62,62,598,9.65\nTelescopic Pruner,121,121,967,8\nNail Puller,19,19,135,7.11\nPry Bar,12,12,81,6.75\nWonder Bar,38,38,280,7.37\nAllen Wrench Sets,6,6,48,8\nBasin Wrench,1,1,5,5\nAdjustable Wrench,20,20,128,6.4\nBack Saws,19,19,144,7.58\nCrosscut Saws,41,41,490,11.96\nDrywall Saws,27,27,175,6.49\nKey Hole Saws,9,9,66,7.34\nManual Mutt Scraper,1,1,5,5\nPaint Scraper,15,15,83,5.54\nFlat Screwdrivers,6,6,28,4.67\nPhillips Screwdrivers,31,31,182,5.88\nTorx Screwdrivers,2,2,8,4\nScrewdriver Sets,1,1,3,3\nGrass Shears,27,27,148,5.49\nDigging Fork,82,82,551,6.72\nRoofing Shovel,8,8,56,7\nSnow Shovel,27,27,133,4.93\nManual Staple Guns,48,48,445,9.28\nCircuit Testers,8,8,70,8.75\nVoltage Tester,8,8,60,7.5\nHand Tile Cutter,15,15,103,6.87\nTile Nipper,15,15,96,6.4\nManual Hedge Trimmers,41,40,384,9.6\nFloat,32,32,242,7.57\nRoto Zip,1,1,5,5\nWheelbarrow,173,173,1156,6.69\nDrill Press Clamps,5,5,37,7.4\nAngle Grinders,69,69,424,6.15\nLighting,14,14,128,9.15\nHanging Lights,12,12,262,21.84\nStanding Work Lights,2,2,12,6\nSafety Equipment,5,5,37,7.4\nCompound Miter Saw,123,123,639,5.2\nElectric Concrete Stirrers,17,17,143,8.42\nVises,14,14,105,7.5\nDrywall Tools,43,43,313,7.28\nJoint Knives,9,9,92,10.23\nTaping Knives,45,45,320,7.12\nPruning Shears,74,74,547,7.4\nFruit Pickers,65,65,758,11.67\nFish Tapes,29,29,187,6.45\nWire Strippers,9,9,57,6.34\nRebar Cutters & Benders,8,7,66,9.43\nKids & Baby,18,18,294,16.34\nDrill Bits,1,1,7,7\nSteel Rake,51,51,575,11.28\nLeaf Rake,105,105,841,8.01\nWeeding Rake,10,10,57,5.7\nGarden Tools,22,22,112,5.1\nBroad Forks,18,18,115,6.39\nPressure Washer Attachments,101,101,800,7.93\nLocking Pliers,2,2,16,8\nFraming Hammers,1,1,42,42\nTack Hammers,1,1,7,7\nGarden Hoses,9,9,235,26.12\nMiter Saw Blades,28,28,166,5.93\nCordless Tool Batteries,256,256,1774,6.93\nFlooring Tools,3,3,25,8.34\nWire Brushes,1,1,7,7\nPower Tool Accessories,11,11,80,7.28\n') as file:
    for i,r in enumerate(csv.DictReader(file),1):
        items.append([r['Tool Type'],int(r['Loans']),int(r['Completed Loans']),int(r['Total Days Out'])])
assert len(items)==197 and all(0<r[2]<=r[1] for r in items)
def fit(rows):
    x=[r[2] for r in rows];y=[r[3] for r in rows]
    return [st.mean(b/a for a,b in zip(x,y)),sum(y)/sum(x),sum(a*b for a,b in zip(x,y))/sum(a*a for a in x)]
def test(rows):
    train=[r for i,r in enumerate(rows,1) if i%5];control=rows[4::5]
    scores=[]
    for b in fit(train):
        errors=[b*r[2]-r[3] for r in control]
        scores.append([b,st.mean(map(abs,errors)),math.sqrt(st.mean(e*e for e in errors)),100*sum(map(abs,errors))/sum(r[3] for r in control)])
    return scores
def simulate(mu,L,K,seed):
    """52 недели. Столбцы журнала описаны в книге расчётов."""
    assert 7<=L<=14 and K>=1 and mu>0
    prev=long=0
    journal=[]
    for t in range(1,53):
        seed=16807*seed%2147483647
        demand=max(0,math.floor(mu+math.sqrt(3*mu)*(2*seed/2147483647-1)+.5))
        returns=prev-long
        available=K-long
        issue=min(available,demand)
        out=long+issue
        long=math.floor(issue*(L/7-1)+.5)
        assert prev+issue-returns==out<=K and 0<=long<=issue
        journal.append([t,seed,demand,returns,available,issue,demand-issue,long,out,K-out])
        prev=out
    for i,returned in enumerate([prev-long,long],53):
        prev-=returned
        journal.append([i,0,0,returned,K-prev,0,0,0,prev,K-prev])
    assert sum(r[5]-r[3] for r in journal)==0
    return journal
def forecast(g=.033,K=340,base=13767):
    errors=test(items)
    best=min(range(3),key=lambda j:errors[j][2])
    L=fit(items)[best]
    years=[];weeks=[]
    for year in range(2028,2031):
        plan=base*(1+g)**(year-2025)
        runs=[]
        for seed in [103,104,105]:
            j=simulate(plan/52,L,K,seed)
            weeks.extend([[year,seed]+r for r in j])
            D,Q,R,F,B=[sum(r[i] for r in j[:52]) for i in [2,5,3,6,8]]
            runs.append([D,Q,R,Q-R,F,B])
        d,q,r,h,f,b=[st.mean(col) for col in zip(*runs)]
        assert abs(d-q-f)<1e-8 and abs(q-r-h)<1e-8
        years.append([year,plan,L*plan,d,q,r,h,f,100*f/d,100*b/(52*K)])
    return dict(scores=errors,coefficients=fit(items),winner=best+1,years=years),weeks
if __name__=='__main__':
    data,weeks=forecast()
    print(json.dumps(data,indent=2))
