let cpuChart = null;
let ramChart = null;
let diskChart = null;

async function loadChart(){

    const response = await fetch("/history");

    const data = await response.json();

    const labels = data.cpu.map((_,i)=>i+1);

    if(cpuChart) cpuChart.destroy();
    if(ramChart) ramChart.destroy();
    if(diskChart) diskChart.destroy();

    cpuChart = new Chart(document.getElementById("cpuChart"),{

        type:"line",

        data:{
            labels:labels,
            datasets:[{
                label:"CPU %",
                data:data.cpu,
                borderColor:"red",
                fill:false
            }]
        }

    });

    ramChart = new Chart(document.getElementById("ramChart"),{

        type:"line",

        data:{
            labels:labels,
            datasets:[{
                label:"RAM %",
                data:data.ram,
                borderColor:"green",
                fill:false
            }]
        }

    });

    diskChart = new Chart(document.getElementById("diskChart"),{

        type:"line",

        data:{
            labels:labels,
            datasets:[{
                label:"Disk %",
                data:data.disk,
                borderColor:"blue",
                fill:false
            }]
        }

    });

}

loadChart();

setInterval(loadChart,2000);