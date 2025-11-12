let idade = 18;

if(idade >= 18){
    console.log("Você é maior de idade")
}else{
    console.log("Você é menor de idade")
}

function IMC(peso, altura){
    return peso/(altura*altura)
}

//=====================================================================//

function classificaIMC(imc){
    if (imc < 18.5){
        return "Abaixo do peso"
    } else if(imc < 24.9){
        return "Peso normal"
    } else if(imc < 29.9){
        return "Sobrepeso"
    } else if(imc < 34.9){
        return "Obesidade I"
    } else if(imc < 39.9){
        return "Obesidade II"
    } else{
        "Obesidade III"
    }
}

let peso = 70;
let altura = 2.0;
let imc = IMC(peso, altura);
let classificacaoIMC = classificaIMC(imc);

console.log('IMC: ', imc);
console.log("Classificação do seu IMC: ", classificacaoIMC);

for (let i = 1; i <= 5; i++){
    if (i % 2 === 0){
        console.log("par", i)
    } else {
        console.log("impar", i)
    }
}