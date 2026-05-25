php built-in server is soooo convenient and easy to use
<?php

if(isset($_GET['a_param_you_never_guess'])) {
    $url = $_GET['url'];

    if(strlen($url) > 70){
        die("too long!!!");
    }
    if(preg_match("/config/i", $url)){
        die("no config");
    }
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, $url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_TIMEOUT, 5);   // The only weakness of it is that it’s single-threaded, so you have to stop it manually when it seems no reaction
    
    $response = curl_exec($ch);

    if($response === false){
        $errorMessage = curl_error($ch);
        echo $errorMessage;
        //i tried, but system("echo 'slaveof no one' | nc localhost 6379"); never return !!! 
        system("echo 'slaveof no one' | nc -w 1 localhost 6379");
        system("rm ./dump.rdb -rf");
    }

    curl_close($ch);
    echo $response;
}
