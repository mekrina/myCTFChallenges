<?php

if($_FILES['userfile']['size'] > 2048){
    die("file too large!!!");
}

$uploaddir = './';

$upload_file_name = $_FILES['userfile']['name'];

$pathinfo = pathinfo($upload_file_name);

$blacklist = ['phar', 'php', 'phtml', '.user.ini'];

if(in_array($pathinfo['extension'], $blacklist)){
    die("hacker!!!");
}

// $content = file_get_contents($_FILES['userfile']['tmp_name']);

// if(!(strpos($content, "\\") === false && strpos($content, "php_value") === false)){
//     die('no new line ("\\") and no php_value');
// }

$filename = $pathinfo['basename'];
$uploadfile = $uploaddir . $filename;

echo '<pre>';
if (move_uploaded_file($_FILES['userfile']['tmp_name'], $uploadfile)) {
    echo "File successfully uploaded.\n";
} else {
    echo "upload failed !! \n";
}

print_r($_FILES);

print "</pre>";

?>